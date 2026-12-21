# Python imports
from sqlalchemy import select
from sqlalchemy.orm import Session

# App files
from app.models import models
from app.utils.converters import duration_to_seconds
from tests.test_data.oper_vidList_results import OperVideoList

def create_video(db_session: Session, id_or_idx: str | int):
    oper = OperVideoList()
    thumbnail = oper.get_thumbnail_qlty(id_or_idx, "standard")

    video = models.Video (
        video_id = oper.get_video_id(id_or_idx),
        title = oper.get_title(id_or_idx),
        channel_id = oper.get_channel_id(id_or_idx),
        thumbnail_url = thumbnail.get("url"),
        thumbnail_width = thumbnail.get("width"),
        thumbnail_height = thumbnail.get("height"),
        duration_sec = duration_to_seconds(oper.get_duration(id_or_idx)),
        channel = models.Channel(
            channel_id = oper.get_channel_id(id_or_idx),
            name = "Test Channel Name"
        ),
    )

    db_session.add(video)
    db_session.flush()

    return video


def get_video_by_id(db_session: Session, id: str):
    return db_session.query(models.Video).filter(models.Video.video_id == id).first()


def get_user_by_auth_id(db_session: Session, auth_id: str) -> models.User | None:
    return db_session.execute(
        select(models.User)
        .where(models.User.auth_id == auth_id)
    ).scalar_one_or_none()


def get_channel_by_id(db_session: Session, channel_id: str) -> models.Channel | None:
    return db_session.execute(
        select(models.Channel)
        .where(models.Channel.channel_id == channel_id)
    ).scalar_one_or_none()