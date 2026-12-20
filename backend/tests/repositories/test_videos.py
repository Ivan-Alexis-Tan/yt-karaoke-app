import pytest

from tests.repositories.fxtrs_and_preps import create_videos
from tests.test_data.oper_vidList_results import OperVideoList
from app.repositories.videos import videos_are_in_db
from app.models import models

@pytest.mark.usefixtures("create_videos")
@pytest.mark.parametrize("video_ids, expected", [
    (["e25XlvKe1Wk"], ["e25XlvKe1Wk"]),         # One existing id 
    (["e25XlvKe1W0"], None),                    # Non-existing id
    (                                           # Two existing id
        ['e25XlvKe1Wk', 'gfzb3lcZjRg'], 
        ['e25XlvKe1Wk', 'gfzb3lcZjRg']
    ),
    (                                           # Two existing and one non-existing ID
        ['e25XlvKe1Wk', 'gfzb3lcZjRg', 'e25XlvKe1W0'], 
        ['e25XlvKe1Wk', 'gfzb3lcZjRg']
    ),
    (None, None),                               # None ID
    ([], None)                                  # Empty list
])
def test_videos_are_in_db_id_list(db_session, video_ids: list[str], expected: list[str] | None):
    assert videos_are_in_db(video_ids, db_session, frmt="id_list") == expected


@pytest.mark.usefixtures("create_videos")
@pytest.mark.parametrize("video_ids, expected", [
    (["e25XlvKe1Wk"], [OperVideoList().mk_video_model_obj("e25XlvKe1Wk")]), # One existing id 
    (["e25XlvKe1W0"], None),                                                # Non-existing id
    (['e25XlvKe1Wk', 'gfzb3lcZjRg'], [                                      # Two existing id
        OperVideoList().mk_video_model_obj("e25XlvKe1Wk"), 
        OperVideoList().mk_video_model_obj("gfzb3lcZjRg"),
    ]),
    (['e25XlvKe1Wk', 'gfzb3lcZjRg', 'e25XlvKe1W0'], [                       # Two existing and one non-existing ID
        OperVideoList().mk_video_model_obj("e25XlvKe1Wk"),
        OperVideoList().mk_video_model_obj("gfzb3lcZjRg"), 
    ]),
    (None, None),                                                           # None ID
    ([], None)                                                              # Empty list
])
def test_videos_are_in_db_model_list(db_session, video_ids: list[str], expected: list[models.Video] | None):
    videos = videos_are_in_db(video_ids, db_session, "model_list")

    if expected is None:
        assert videos is None
    else:
        assert len(videos) == len(expected)

        for idx, video in enumerate(videos):
            expected_vid = expected[idx]
            assert video.video_id == expected_vid.video_id
            assert video.channel_id == expected_vid.channel_id
            assert video.title == expected_vid.title
            assert video.duration_sec == expected_vid.duration_sec