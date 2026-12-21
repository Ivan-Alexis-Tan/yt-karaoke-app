# Python imports
from datetime import datetime, timezone

# App files
from app.db import db_dependency
from app.models import models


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
            played_at=currentTime or datetime.now(timezone.utc)
        )
    )
    db.commit()