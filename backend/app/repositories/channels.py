from sqlalchemy import select
from typing import Literal

from app.db import db_dependency
from app.models import models

def channels_are_in_db(
    channel_ids: list[str], 
    db: db_dependency, 
    frmt: Literal["model_list", "id_list"] = "model_list"
):
    """## Function
    Queries existing channels based on the list of IDs passed.
    
    ### Returns:
    - list of `models.Channel` (default)
    - list of id strings"""

    if not channel_ids:
        return None
    
    query = db.execute(
        select(models.Channel)
        .where(models.Channel.channel_id.in_(channel_ids))
    ).scalars().all()

    if frmt == "id_list":
        return [channel.channel_id for channel in query]

    return query


def not_in_channels_db(channel_ids: list[str], db: db_dependency) -> list[str] | None:
    in_db = channels_are_in_db(channel_ids, db, frmt="id_list") 

    if not in_db:
        return None

    return [
        channel_id for channel_id in channel_ids
        if channel_id not in in_db
    ]