from sqlalchemy import select

from app.models.models import User
from app.db import db_dependency

def get_user_by_auth_id(auth_id: str, db: db_dependency) -> User | None:
    """Get one user from database by passing `auth_id`."""

    return db.execute(
        select(User)
        .where(User.auth_id == auth_id)
    ).scalar()