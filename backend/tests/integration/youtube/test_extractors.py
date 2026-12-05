import pytest
from app.integration.youtube.extractors import extract_yt_list_data, extract_yt_search_data
from tests.test_data.yt_video_list_result import test_data as vid_list_test_data
from tests.test_data.yt_search_result import test_data as search_list_test_data

def test_extract_yt_list_data():
    yt_list_data = vid_list_test_data['sample_data']
    yt_list_expected = vid_list_test_data['expected_output']

    assert extract_yt_list_data(yt_list_data) == yt_list_expected


def test_extract_yt_search_data():
    yt_search_data = search_list_test_data['sample_data']
    yt_search_expected = search_list_test_data['expected_output']

    assert extract_yt_search_data(yt_search_data) == yt_search_expected