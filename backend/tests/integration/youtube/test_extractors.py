# Python Import
import pytest

# Types
from app.type.thumnail_snippet import YtThumbnailDict
from app.type.yt_search_response import YtSearchItem, YTSearchListResponse
from app.type.yt_video_response import YTVideoListResponse

# App files
from app.integration.youtube.extractors import extract_thumbnail, extract_yt_list_data, extract_yt_search_data
from tests.test_data.yt_video_list_result import test_data as vid_list_test_data
from tests.integration.youtube import data_prep
from tests.test_data.oper_search_result import OperSearchList
from tests.test_data.oper_vidList_results import OperVideoList

@pytest.fixture
def search_list():
    return OperSearchList()


@pytest.fixture
def video_list():
    return OperVideoList()


# ===================================================================
# Test extract_thumbnail()
thumbnl_test_data = data_prep.thumbnail_key_guard_params()

@pytest.mark.parametrize("thumbnl_input, expected", [
    (thumbnl_test_data['complete']['test_data'], thumbnl_test_data['complete']['expected']),
    (thumbnl_test_data['medium_and_default']['test_data'], thumbnl_test_data['medium_and_default']['expected']),
    (thumbnl_test_data['no_high']['test_data'], thumbnl_test_data["no_high"]['expected']),
    (thumbnl_test_data['no_standard']['test_data'], thumbnl_test_data['no_standard']['expected']),
    (thumbnl_test_data['only_default']['test_data'], thumbnl_test_data['only_default']['expected']),
])
def test_thumbnail_key_guard(thumbnl_input: YtSearchItem, expected: YtThumbnailDict):
    assert extract_thumbnail(thumbnl_input) == expected


# ===================================================================
# Testing extract_yt_list_data()
def test_extract_yt_list_data():
    yt_list_data = vid_list_test_data['sample_data']
    yt_list_expected = vid_list_test_data['expected_output']

    assert extract_yt_list_data(yt_list_data) == yt_list_expected


def test_extract_yt_list_error_data(search_list: OperSearchList):
    # Error Test: Passing 'searchList' Kind Response
    error_data: YTSearchListResponse = {
        **search_list.data,
        "items": search_list.items[:3],
    }

    with pytest.raises(ValueError, match="Must pass a 'youtube#videoListResponse' kind."):
        assert extract_yt_list_data(error_data)


# ===================================================================
# Testing extract_yt_search_data() 
def test_extract_yt_search_data():
    yt_search_data = data_prep.search_list_test_data['sample_data']
    yt_search_expected = data_prep.search_list_test_data['expected_output']

    assert extract_yt_search_data(yt_search_data) == yt_search_expected


def test_extract_yt_search_error_data(video_list: OperVideoList):
    # Error Test: Passing 'videoList' Kind Response
    error_data: YTVideoListResponse = {
        **video_list.data,
        "items": video_list.items[:3]
    }

    with pytest.raises(ValueError, match="Must pass a 'youtube#searchListResponse' kind."):
        assert extract_yt_search_data(error_data)