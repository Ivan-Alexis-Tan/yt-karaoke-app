from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from starlette import status
from datetime import datetime, timedelta

from app.type.parsed_YtApi import ParsedYtVideo

from app.core import config
from app.db import db_dependency
from app.schema import responses as res_schema
from app.schema import requests as req_schema
from app.schema.mappers import mapVideoListResponse
from app.repositories import users as users_repo
from app.models import models
from app.cache import cache
from app.utils import yt_fetchers, parsers

history_router = APIRouter(prefix="/api", tags=["history"])

@history_router.post("/history", status_code=status.HTTP_201_CREATED, response_model=res_schema.VideoListResponse)
async def save_video_to_history(request: req_schema.HistoryCreateReq, bg_tasks: BackgroundTasks, db: db_dependency) -> res_schema.VideoListResponse:
    """Records the video played in history in the database.
    - Checks if a user logged in.
    - Checks if video recently recorded in the history.
    - If already in history and not 5 minutes have passed yet, don't record.
    - Checks if the app allows recording to history.
    - If all checks are good, record the video in history."""
    
    now = datetime.utcnow()
    video_id = request.video_id
    auth_id = request.auth_id
    current_user = None

    # Checks if no user is logged in
    if auth_id != "null":
        current_user = users_repo.get_user_by_auth_id(auth_id, db)

    # Checks if the video is in the database
    video = db.execute(
        select(models.Video)
        .options(selectinload(models.Video.history))
        .filter(
            models.Video.video_id == video_id,
        )
    ).scalar()

    # If not in database, fetch metadata from YouTube API then save to database
    if not video:
        fetched = await yt_fetchers.req_yt_video(video_id)
        parsed = parsers.parse_yt_video_list(fetched)

        # Background tasks for 
        bg_tasks.add_task(
            cache.save_videos_to_db,
            parsed_video_list=parsed,
            db=db,
        )

        video = mapVideoListResponse(parsed[0])
        bg_tasks.add_task(
            to_history,
            video=video,
            current_user=current_user,
            now=now,
            db=db,
        )

        return video

    bg_tasks.add_task(
        to_history,
        video=video,
        current_user=current_user,
        now=now,
        db=db,
    )

    return mapVideoListResponse(video)


async def to_history(video: res_schema.VideoListResponse | models.Video, current_user: models.User | None, now: datetime, db: db_dependency):
    if isinstance(video, models.Video):
        history_len = len(video.history)

        if history_len >= 1:
            current_history = video.history[history_len - 1]

            # Calculates the recording cooldown to avoid unintentional duplicate history records
            if (current_history.played_at + timedelta(minutes=5)) > now:
                print(f">> Wait for 5 minutes to avoid history duplication")
                return  

    # Checks if the app allows recording to history
    if config.RECORD_TO_HISTORY != "TRUE":
        print(">> Recording to history is disabled.")
        return

    # The actual recording function
    await cache.save_to_history(
        video_id=video.video_id, 
        current_user=current_user, 
        currentTime=now, 
        db=db
    )

    print(">> Successfully added to history.\n")