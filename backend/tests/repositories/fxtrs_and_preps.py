import pytest

from app.models import models
from tests.test_data.oper_vidList_results import OperVideoList


def mk_channels_ojb():
    oper = OperVideoList()

    return [
        models.Channel(
            channel_id = oper.get_channel_id("e25XlvKe1Wk"),
            name = oper.get_channel_title("e25XlvKe1Wk")
        ),
        models.Channel(
            channel_id = oper.get_channel_id("gfzb3lcZjRg"),
            name = oper.get_channel_title("gfzb3lcZjRg")
        )
    ]


def mk_videos_obj():
    oper = OperVideoList()
    
    return [
        models.Video(
            video_id = "e25XlvKe1Wk",
            title = oper.get_title("e25XlvKe1Wk"),
            channel_id = oper.get_channel_id("e25XlvKe1Wk"),
            thumbnail_url = oper.get_thumbnail_qlty("e25XlvKe1Wk", "default").get("url"),
            thumbnail_width = oper.get_thumbnail_qlty("e25XlvKe1Wk", "default").get("width"),
            thumbnail_height = oper.get_thumbnail_qlty("e25XlvKe1Wk", "default").get("height"),
            duration_sec = oper.get_duration("e25XlvKe1Wk", frmt="seconds"),
        ),
        models.Video(
            video_id = "gfzb3lcZjRg",
            title = oper.get_title("gfzb3lcZjRg"),
            channel_id = oper.get_channel_id("gfzb3lcZjRg"),
            thumbnail_url = oper.get_thumbnail_qlty("gfzb3lcZjRg", "default").get("url"),
            thumbnail_width = oper.get_thumbnail_qlty("gfzb3lcZjRg", "default").get("width"),
            thumbnail_height = oper.get_thumbnail_qlty("gfzb3lcZjRg", "default").get("height"),
            duration_sec = oper.get_duration("gfzb3lcZjRg", frmt="seconds"),
        ),
    ]


@pytest.fixture
def create_channel(db_session):
    channels = mk_channels_ojb()
    db_session.add_all(channels)
    db_session.flush()

    return channels


@pytest.fixture
def create_videos(db_session):
    channels = mk_channels_ojb()
    db_session.add_all(channels)
    db_session.flush()

    videos = mk_videos_obj()
    db_session.add_all(videos)
    db_session.flush()

    return videos