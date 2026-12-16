import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import models
from tests.conftest import db_session

# Helper functions and Fixtures =============================================
def get_channel_by_id(db_session: Session, channel_id: str) -> models.Channel | None:
    return db_session.execute(
        select(models.Channel)
        .where(models.Channel.channel_id == channel_id)
    ).scalar_one_or_none()


@pytest.fixture
def create_channel(db_session):
    channel = models.Channel(
            channel_id = "e25XlvKe1Wk",
            name = "Test Channel",
        )
    
    db_session.add(channel)
    db_session.flush()

    return channel


# Test Functions ===============================================================
@pytest.mark.usefixtures("create_channel")
def test_create_channel(db_session):
    channel = get_channel_by_id(db_session, "e25XlvKe1Wk")

    assert channel.channel_id == "e25XlvKe1Wk"
    assert channel.name == "Test Channel"


def test_update_channel(db_session, create_channel):
    channel = create_channel
    channel.name = "Updated Test Name"
    db_session.flush()

    updated = get_channel_by_id(db_session, "e25XlvKe1Wk")
    assert updated is not None
    assert updated.name == "Updated Test Name"
    assert updated.channel_id == "e25XlvKe1Wk"


def test_delete_channel(db_session, create_channel):
    db_session.delete(create_channel)
    db_session.flush()

    deleted = get_channel_by_id(db_session, "e25XlvKe1Wk")
    assert deleted is None

    with pytest.raises(AttributeError):
        deleted.channel_id