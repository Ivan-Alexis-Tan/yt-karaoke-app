from sqlalchemy.orm import selectinload

from app.db import db_dependency
from app.models.models import Video

def get_video_in_db(video_id: str, db: db_dependency) -> Video | None:
    """Queries a single video from database along with its channel details."""

    return (
        db.query(Video)
        .options(selectinload(Video.channel))
        .filter(Video.video_id == video_id)
        .first()
    )