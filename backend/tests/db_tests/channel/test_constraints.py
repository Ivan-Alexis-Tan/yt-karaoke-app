import pytest
from sqlalchemy.exc import IntegrityError, DataError

from app.models import models
from tests.db_tests.channel.test_crud import create_channel

def test_uniq_channel_id(db_session, create_channel):
    ok_channel = create_channel

    assert ok_channel is not None
    assert ok_channel.channel_id == "e25XlvKe1Wk"
    assert ok_channel.name == "Test Channel"

    dupl_channel = models.Channel(
        channel_id = "e25XlvKe1Wk", 
        name = "Test channel duplicate"
    )

    db_session.add(dupl_channel)
    
    with pytest.raises(IntegrityError):
        db_session.flush()


def test_ok_str50_ch_name(create_channel):
    ok_channel = create_channel

    assert ok_channel is not None
    assert len(ok_channel.name) <= 50
    assert ok_channel.channel_id == "e25XlvKe1Wk"
    assert ok_channel.name == "Test Channel"


def test_error_str50_ch_name(db_session):
    error_channel = models.Channel(
        channel_id = "gfzb3lcZjRg",
        name = "Test channel 2" * 5
    )

    assert len(error_channel.name) >= 50
    db_session.add(error_channel)

    with pytest.raises(DataError):
        db_session.flush()