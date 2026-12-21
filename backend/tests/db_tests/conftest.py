# Python file
from datetime import datetime
import pytest

# App files
from app.models import models

@pytest.fixture
def create_user(db_session) -> models.User:
    user = models.User(
        auth_id = "1234567890",
        provider = "google",
        email = "testemail@gmail.com",
        name = "Test Username",
        picture = None,
        created_at = datetime(2000, 1, 1),
        role = "USER"
    )

    db_session.add(user)
    db_session.flush()

    return user


@pytest.fixture
def create_channel(db_session):
    channel = models.Channel(
        channel_id = "e25XlvKe1Wk",
        name = "Test Channel",
    )
    
    db_session.add(channel)
    db_session.flush()

    return channel