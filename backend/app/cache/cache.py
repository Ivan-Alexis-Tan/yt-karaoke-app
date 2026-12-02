from datetime import datetime

from app.db import db_dependency
from app.models import models
from app.schema.mappers import ParsedYtVideo

async def async_cache_videos(parsed_video_list: list[ParsedYtVideo], db: db_dependency) -> None:
    """Saves videos to the database while checking the video channels exists as well.
    - Accepts parsed video list.
    - Saves video channels to database if isn't yet.
    - Then saves the video to database after to avoid row insertion conflict."""

    now = datetime.utcnow()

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


async def save_to_history(
    video_id: str, 
    db: db_dependency, 
    current_user: models.User | None = None, 
    currentTime: datetime | None = None
) -> None:
    """Records video to history in the database."""
    
    db.add(
        models.History(
            user_id=current_user.id if current_user is not None else None,
            video_id=video_id,
            played_at=currentTime or datetime.utcnow()
        )
    )
    db.commit()