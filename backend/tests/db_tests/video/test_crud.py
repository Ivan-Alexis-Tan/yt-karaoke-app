import pytest
from tests.db_tests.utils import create_video, get_video_by_id

def test_create_video(db_session):
    create_video(db_session, 0)

    created = get_video_by_id(db_session, "e25XlvKe1Wk")
    assert created is not None
    assert created.video_id == "e25XlvKe1Wk"
    assert created.duration_sec == 295
    assert created.channel_id == "UCRoAoGqqLuOIWztkcxUiYoA"


def test_update_video(db_session):
    video = create_video(db_session, 0)

    video.title = "Updated Video Title"
    db_session.flush()

    updated = get_video_by_id(db_session, "e25XlvKe1Wk")
    assert updated is not None
    assert updated.title == "Updated Video Title"


def test_delete_video(db_session):
    video = create_video(db_session, 0)
    assert video is not None

    db_session.delete(video)
    db_session.flush()

    deleted = get_video_by_id(db_session, "e25XlvKe1Wk")
    assert deleted is None