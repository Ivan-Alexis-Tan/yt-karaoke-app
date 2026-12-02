from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from starlette import status
from datetime import datetime, timedelta

from app.core import config
from app.db import db_dependency
from app.schema import responses as res_schema
from app.schema import requests as req_schema
from app.schema.mappers import mapVideoListResponse
from app.repositories import users as users_repo
from app.models import models
from app.cache import cache
from app.utils import yt_fetchers, parsers
from app.services.history import record_to_history

history_router = APIRouter(prefix="/api", tags=["history"])

@history_router.post("/history", status_code=status.HTTP_201_CREATED, response_model=res_schema.VideoListResponse)
async def save_video_to_history(request: req_schema.HistoryCreateReq, bg_tasks: BackgroundTasks, db: db_dependency) -> res_schema.VideoListResponse:
    """## Function
    Records the video played in history in the database.
    - Checks if a user logged in.
    - Checks if the video is in the database; if not, fetch from Youtube API then save to database.
    - Schedule background tasks then return the video metadata.
    
    ## Background Tasks
    ### Background Task 1 - Saving New Karaoke Video
    - Only runs if the video metadata not yet in the database.
    1. Fetches YouTube API metadata then parses the response JSON.
    2. Saves video channels to database if isn't yet.
    3. Then saves the video to database after to avoid row insertion conflict.

    ### Background Task 2 - Saving Video to the Database:
    1. Checks if video recently recorded in the history.
    2. If already in history and not 5 minutes have passed yet, don't record.
    3. Checks if the app allows recording to history.
    4. If all checks are good, record the video in history."""

    # Defining necessary variables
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

    # If video already in database, save to history as background task
    if video:
        bg_tasks.add_task(
            record_to_history,
            video=video,
            current_user=current_user,
            now=now,
            db=db,
        )
        return mapVideoListResponse(video)

    # If video not in database, fetch metadata from YouTube API then save to database
    fetched = await yt_fetchers.req_yt_video(video_id)
    parsed = parsers.parse_yt_video_list(fetched)

    # Background tasks for saving video and recording it to the history to the database 
    bg_tasks.add_task(
        cache.save_videos_to_db,
        parsed_video_list=parsed,
        db=db,
    )

    video = mapVideoListResponse(parsed[0])     # Maps parsed video metadata
    bg_tasks.add_task(
        record_to_history,
        video=video,
        current_user=current_user,
        now=now,
        db=db,
    )

    return video    