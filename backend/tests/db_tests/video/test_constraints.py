import pytest
from sqlalchemy.exc import DataError, IntegrityError

from app.models import models
from app.utils.converters import duration_to_seconds
from tests.db_tests.utils import create_video, get_video_by_id
from tests.test_data.oper_vidList_results import OperVideoList

@pytest.fixture
def oper_vidList():
    return OperVideoList()


def test_ok_str50_id(db_session):
    ok_video = create_video(db_session, 0)

    assert ok_video is not None
    assert len(ok_video.video_id) <= 50
    assert ok_video.video_id == "e25XlvKe1Wk"


def test_error_str50_id(db_session, oper_vidList: OperVideoList):
    id_or_idx = 0
    thumbnail = oper_vidList.get_thumbnail_qlty(id_or_idx, "standard")

    error_video = models.Video (
        video_id = oper_vidList.get_video_id(id_or_idx) * 10,
        title = oper_vidList.get_title(id_or_idx),
        channel_id = oper_vidList.get_channel_id(id_or_idx),
        thumbnail_url = thumbnail.get("url"),
        thumbnail_width = thumbnail.get("width"),
        thumbnail_height = thumbnail.get("height"),
        duration_sec = duration_to_seconds(oper_vidList.get_duration(id_or_idx)),
        channel = models.Channel(
            channel_id = oper_vidList.get_channel_id(id_or_idx),
            name = "Test Channel Name"
        ),
    )

    assert len(error_video.video_id) > 50

    db_session.add(error_video)

    with pytest.raises(DataError):
        db_session.flush()


def test_dupl_id(db_session, oper_vidList: OperVideoList):
    video = create_video(db_session, 0)

    assert video is not None
    assert video.video_id == "e25XlvKe1Wk"                      # ID will be used as reference for duplication

    # Tests Duplicate video_id
    id_or_idx = 1
    thumbnail = oper_vidList.get_thumbnail_qlty(id_or_idx, "standard")

    error_video = models.Video (
        video_id = "e25XlvKe1Wk",                               # Similar ID on `video` var
        title = oper_vidList.get_title(id_or_idx),
        channel_id = oper_vidList.get_channel_id(id_or_idx),
        thumbnail_url = thumbnail.get("url"),
        thumbnail_width = thumbnail.get("width"),
        thumbnail_height = thumbnail.get("height"),
        duration_sec = duration_to_seconds(oper_vidList.get_duration(id_or_idx)),
        channel = models.Channel(
            channel_id = oper_vidList.get_channel_id(id_or_idx),
            name = "Test Channel Name"
        ),
    )

    db_session.add(error_video)

    assert error_video.video_id == "e25XlvKe1Wk"                # Similar ID on `video` var

    with pytest.raises(IntegrityError):
        db_session.flush()

