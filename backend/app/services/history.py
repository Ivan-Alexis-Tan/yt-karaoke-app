# Python imports
from datetime import datetime, timedelta

# App files
from app.db import db_dependency
from app.core import config
from app.models import models
from app.repositories import history as hist_repo
from app.schema import responses as res_schema

async def record_to_history(
    video: res_schema.VideoListResponse | models.Video, 
    current_user: models.User | None, 
    now: datetime, 
    db: db_dependency
) -> None:
    """## Function
    Record a karaoke video into history in the database.
    - An async function to work with background tasks.
    1. Queries latest record in history based on current user. 
    2. Saves to the history if latest record have passed 5 minutes; if not, it's not recorded and have to wait.
    3. Checks if the app allows recording to history.
    4. If all checks are met, will be recorded to the history in the database."""

    # Query latest record in the history by user
    latest_record = (
        db.query(models.History)
        .filter(
            models.History.video_id == video.video_id,
            models.History.user_id == (current_user.id if current_user else None),
        )
        .order_by(models.History.played_at.desc())
        .first()
    )
    
    # Calculates the recording cooldown to avoid unintentional duplicate history records
    if latest_record and (latest_record.played_at + timedelta(minutes=5)) > now:
        print(">> Wait for 5 minutes to avoid history duplication.")
        return  
    
    # Checks if the app allows recording to history
    if config.RECORD_TO_HISTORY != "TRUE":
        print(">> Recording to history is disabled.")
        return

    # The actual recording function
    await hist_repo.save_to_history(
        video_id=video.video_id, 
        current_user=current_user, 
        currentTime=now, 
        db=db
    )

    print(">> Successfully added to history.\n")