# Python Imports
import pytest
from typing import List 

# Types
from app.type.parsed_YtApi import ParsedYtVideo, ParsedYtSearch
from app.models import models
from app.schema.responses import VideoListResponse

# App Files
from app.schema.mappers import map_videoList_response
from tests.schema.data_prep import prep_map_vidlist_res_data

map_vidlist_res_data = prep_map_vidlist_res_data()

@pytest.mark.parametrize("params, expected", [
    (map_vidlist_res_data["test_data"]["parsed_yt_search"], map_vidlist_res_data["expected"]["parsed_yt_search"]),
    (map_vidlist_res_data["test_data"]["parsed_yt_videos"], map_vidlist_res_data["expected"]["parsed_yt_videos"]),
    (map_vidlist_res_data["test_data"]["video_models"], map_vidlist_res_data["expected"]["video_models"])
])
def test_map_vidlist_res(params: List[ParsedYtVideo] | List[ParsedYtSearch] | List[models.Video], expected: List[VideoListResponse]):
    output = []
    for param in params:
        output.append(
            map_videoList_response(param)
        )

    assert output == expected
