from typing import TypedDict

# App imports
from app.type.parsed_YtApi import ParsedYtVideo, ParsedYtSearch

class ParsedFetchedSearch(TypedDict):
    etag: str
    data: list[ParsedYtSearch]


class ToSearchCacheVideosType(TypedDict):
    search_id: str
    video_id: str
    channel_id: str
    channel_title: str
    position: int | None