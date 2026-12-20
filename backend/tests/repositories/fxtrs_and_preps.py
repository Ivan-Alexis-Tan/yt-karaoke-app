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
        oper.mk_video_model_obj("e25XlvKe1Wk"),
        oper.mk_video_model_obj("gfzb3lcZjRg"),
    ]


@pytest.fixture
def create_channel(db_session):
    channels = mk_channels_ojb()
    db_session.add_all(channels)
    db_session.flush()

    return channels


@pytest.fixture
def create_videos(db_session):
    videos = mk_videos_obj()
    db_session.add_all(videos)
    db_session.flush()

    return videos