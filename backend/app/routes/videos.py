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
from app.repositories.videos import get_video_in_db
from app.repositories.users import get_user_by_auth_id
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
    """Checks if the video is in the database already. 
    - If saved, return the metadata of the single video.
    - If not, fetch metadata of that single video from YouTube then parse the JSON and returns the response. 
    This also saves the fetched metadata to database in background task."""

    in_db = get_video_in_db(video_id, db)

    if in_db:
        return mapVideoListResponse(in_db)

    fetched = await yt_fetchers.req_yt_video(video_id)
    parsed = parsers.parse_yt_video_list(fetched)

    bg_task.add_task(
        cache.save_videos_to_db,
        parsed_video_list=parsed,
        db=db,
    )


    return mapVideoListResponse(parsed[0])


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