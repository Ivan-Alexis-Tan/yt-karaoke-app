from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from starlette import status
from datetime import datetime, timedelta

from app.core import config
from app.db import db_dependency
from app.schema import responses as response_schema
from app.schema.mappers import mapVideoListResponse
from app.repositories import users as users_repo
from app.models import models
from app.cache import cache
from app.utils import yt_fetchers, parsers

history_router = APIRouter(prefix="/api/history", tags=["history"])

@history_router.post("/{video_id}/history", status_code=status.HTTP_201_CREATED)
async def save_video_to_history(video_id: str, auth_id: str, bg_tasks: BackgroundTasks, db: db_dependency) -> response_schema.VideoListResponse:
    """Records the video played in history in the database.
    - Checks if a user logged in.
    - Checks if video recently recorded in the history.
    - If already in history and not 5 minutes have passed yet, don't record.
    - Checks if the app allows recording to history.
    - If all checks are good, record the video in history."""
    
    now = datetime.utcnow()
    user = None
    user_id = None

    # Checks if no user is logged in
    if auth_id != "null":
        user = users_repo.get_user_by_auth_id(auth_id, db)
        user_id = user.id

    # Checks if the video recently recorded in history in the database
    # exists = db.execute(
    #     select(models.History)
    #     .options(selectinload(models.History.video))
    #     .filter(
    #         models.History.video_id == video_id,
    #         models.History.user_id == user_id,
    #     )
    #     .order_by(models.History.played_at.desc())
    # ).scalar()

    video = db.execute(
        select(models.Video)
        .options(selectinload(models.Video.history))
        .filter(
            models.Video.video_id == video_id,
        )
    ).scalar()

    async def to_history():
        # Calculates the recording cooldown to avoid unintentional duplicate history records
        if video and (video.played_at + timedelta(minutes=5)) > now:
            print(f">> Wait for 5 minutes to avoid history duplication")
            raise HTTPException(
                status_code=status.HTTP_304_NOT_MODIFIED,
                detail="Wait for 5 minutes to avoid history duplication"
            )
    
        # Checks if the app allows recording to history
        if config.RECORD_TO_HISTORY != "TRUE":
            print(">> Recording to history is disabled.")
            raise HTTPException(
                status_code=status.HTTP_202_ACCEPTED,
                detail="Successfully processed the request to record in history"
            )
    
        # The actual recording function
        await cache.save_to_history(
            video_id=video_id, 
            current_user=user, 
            currentTime=now, 
            db=db
        )

    if not video:
        print(">> Does not exists")
        print(f"{video = }")

        fetched = await yt_fetchers.req_yt_video(video_id)
        parsed = parsers.parse_yt_video_list(fetched)

        for key, val in parsed[0].items():
            print(f"{key} = {val}")

        bg_tasks.add_task(
            cache.save_videos_to_db,
            parsed_video_list=parsed,
            db=db,
        )        

        video = mapVideoListResponse(parsed[0])

    print(">> Exists")
    print(f"{video.title = }")

    bg_tasks.add_task(cache.to_history)  

    return mapVideoListResponse(video)