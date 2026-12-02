from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from starlette import status
from sqlalchemy import func, select, exists
from sqlalchemy.orm import contains_eager, selectinload, joinedload
import math
from datetime import datetime, timedelta
from typing import List

from app.models import models
from app.db import db_dependency
from app.core.config import RECORD_TO_HISTORY
from app.schema import requests as request_schema
from app.schema import responses as response_schema
from app.utils import yt_fetchers, parsers
from app.cache import cache
from app.schema.mappers import mapVideoListResponse

videos_router = APIRouter(prefix="/api/videos", tags=["videos"])

@videos_router.get("/random", response_model=List[response_schema.VideoListResponse])
async def get_random_videos(db: db_dependency, payload: request_schema.GetRandVideosRequest = Depends()):
    stmt = (
        select(models.Video)
        .join(models.Video.channel)
        .options(contains_eager(models.Video.channel))
        .filter(
            ~exists().where(
                (models.BannedVideo.video_id == models.Video.video_id)
                | (models.BannedVideo.channel_id == models.Video.channel_id)
            )
        )
        .order_by(func.random())
        .limit(payload.limit)
    )
    pulled = db.execute(stmt).scalars().all()

    return [
        mapVideoListResponse(video)
        for video in pulled
    ]


@videos_router.get("/local", response_model=List[response_schema.VideoListResponse])
async def search_local(query: str, db: db_dependency):
    query = db.execute(
        select(models.Video)
        .where(models.Video.title.ilike(f"%{query}%"))
        .filter(
            ~exists().where(
                (models.BannedVideo.video_id == models.Video.video_id)
                | (models.BannedVideo.channel_id == models.Video.channel_id)
            )
        )
    ).scalars().all()

    return [
        mapVideoListResponse(video)
        for video in query
    ]


@videos_router.get("/{video_id}", response_model=response_schema.VideoListResponse)
async def get_video(video_id: str, db: db_dependency, bg_task: BackgroundTasks):
    in_db = (
        db.query(models.Video)
        .options(selectinload(models.Video.channel))
        .filter(models.Video.video_id == video_id)
        .first()
    )

    if in_db:
        return mapVideoListResponse(in_db)

    fetched = await yt_fetchers.req_yt_video(video_id)
    parsed = parsers.parse_yt_video_list(fetched)

    bg_task.add_task(
        cache.async_cache_videos,
        parsed_video_list=parsed,
        db=db,
    )

    return mapVideoListResponse(parsed)


@videos_router.post("/next_video", status_code=status.HTTP_201_CREATED)
async def to_next_video(init_id: str, next_id: str, db: db_dependency) -> None:
    exists = (
        db.query(models.NextVideo)
        .filter(
            models.NextVideo.init_video_id == init_id,
            models.NextVideo.next_video_id == next_id
        ).first()
    )

    if exists:
        exists.count =+ 1
        raise HTTPException(
            status_code=status.HTTP_204_NO_CONTENT,
            detail="Count modified."
        )

    db.add(models.NextVideo(
        init_video_id = init_id,
        next_video_id = next_id,
        count = 1
    ))
    db.commit()
    


@videos_router.post("/{video_id}/history", status_code=status.HTTP_201_CREATED)
async def record_to_history(video_id: str, auth_id: str, db: db_dependency) -> None:
    """Records the video played in history in the database."""
    
    now = datetime.utcnow()

    # Checks if no user is logged in
    if auth_id != "null":
        user = db.execute(
            select(models.User)
            .where(models.User.auth_id == auth_id)
        ).scalar()

        user_id = user.id
    else:
        user = None
        user_id = None

    # Checks if the video exists in database
    exists = db.execute(
        select(models.History)
        .filter(
            models.History.video_id == video_id,
            models.History.user_id == user_id,
        )
        .order_by(models.History.played_at.desc())
    ).scalar()

    # Calculates the recording cooldown to avoid unintentional duplicate history records
    if exists:
        cooldown = exists.played_at + timedelta(minutes=5)
        remaining_sec = (cooldown - now).total_seconds()
        remaining_min = remaining_sec / 60

        if (cooldown > now):
            print(f">> Wait for {round(remaining_min, 2)} minute(s) cooldown")
            return

    # Checks if the app allows recording to history
    if RECORD_TO_HISTORY != "TRUE":
        print(">> Recording to history is disabled.")
        return

    # The actual recording function
    await cache.cache_history(
        video_id=video_id, 
        current_user=user, 
        currentTime=now, 
        db=db
    )