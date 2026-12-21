# Python imports
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from typing import Literal

# App files
from app.db import db_dependency
from app.models import models
from app.schema.mappers import ParsedYtVideo


def get_video_in_db(video_id: str, db: db_dependency) -> models.Video | None:
    """Queries a single video from database along with its channel details."""

    return (
        db.query(models.Video)
        .options(selectinload(models.Video.channel))
        .filter(models.Video.video_id == video_id)
        .first()
    )


def videos_are_in_db(
    video_ids: list[str], 
    db: db_dependency, 
    frmt: Literal["model_list", "id_list"] = "model_list"
):
    """## Function
    Queries existing videos based on the list of IDs passed.
    
    ### Returns:
    - list of `models.Videos` (default)
    - list of id strings"""

    if not video_ids:
        return None
    
    query = db.execute(
        select(models.Video)
        .where(models.Video.video_id.in_(video_ids))
    ).scalars().all()

    if not query:
        return None

    if frmt == "id_list":
        return [video.video_id for video in query]

    return query


def not_in_videos_db(
    video_ids: list[str], 
    db: db_dependency,
) -> list[str]:
    """## Function
    Returns a list of string IDs that are not yet in the database.
    
    ### *Processes:*
    1. Checks the videos by their IDs if already exists in the database.
    2. Creates new list that only includes the IDs that are not in the database."""

    in_db = videos_are_in_db(video_ids, db, frmt="id_list")

    if not in_db:
        return None

    return [
        video_id for video_id in video_ids
        if video_id not in in_db
    ]


async def save_videos_to_db(parsed_video_list: list[ParsedYtVideo], db: db_dependency) -> None:
    """Saves videos to the database while checking the video channels exists as well.
    - Accepts parsed video list.
    - Saves video channels to database if isn't yet.
    - Then saves the video to database after to avoid row insertion conflict."""

    # Sift necessary data and check if video's channel exists on DB
    db_checker_mapped = [
        {
            "video_id": video['video_id'],
            "channel_id": video["channel_id"],
            "channel_title": video["channel_title"],
            "channel_exists": db.query(models.Channel).filter(models.Channel.channel_id == video["channel_id"]).first(),
        }
        for video in parsed_video_list
    ]

    # Sift channels that are not present on DB
    no_channel = [
        video
        for video in db_checker_mapped if not video["channel_exists"]
    ]

    # Add non-existing channel to the DB
    if len(no_channel) >= 1:
        new_channels = []
        for video in no_channel:
            new_channels.append(models.Channel(
                channel_id=video['channel_id'],
                name=video['channel_title']
            ))

        db.add_all(new_channels)
        db.flush()

    # Creates Video model object then saves to database
    new_videos = [
        models.Video(
            video_id=video["video_id"],
            title=video["video_title"],
            channel_id=video["channel_id"],
            thumbnail_url=video["thumbnail_url"],
            thumbnail_width=video["thumbnail_width"],
            thumbnail_height=video["thumbnail_height"],
            duration_sec=video["duration_sec"],
        )
        for video in parsed_video_list
    ]

    db.add_all(new_videos)
    db.commit()


