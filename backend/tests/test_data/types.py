from typing import TypedDict

from app.type.yt_search_response import YTSearchListResponse
from app.type.yt_video_response import YTVideoListResponse
from app.type.parsed_YtApi import ParsedYtSearch, ParsedYtVideo

class YtVideoListTestData(TypedDict):
    sample_data: YTVideoListResponse
    expected_output: ParsedYtVideo


class YtSearchListTestData(TypedDict):
    sample_data: YTSearchListResponse
    expected_output: ParsedYtSearch