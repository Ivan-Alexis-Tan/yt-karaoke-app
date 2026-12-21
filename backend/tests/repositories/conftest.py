import pytest

from tests.repositories.utils import mk_channels_ojb, mk_videos_obj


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