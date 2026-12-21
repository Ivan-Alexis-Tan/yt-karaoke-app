import pytest

from tests.db_tests.utils import get_channel_by_id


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
        assert deleted.channel_id