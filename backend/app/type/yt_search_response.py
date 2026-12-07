from typing import TypedDict

from app.type.thumnail_snippet import ThumbnailSnippet

class SearchResultID(TypedDict):
    kind: str
    videoId: str


class SearchResultID(TypedDict):
    kind: str
    videoId: str


class PageInfo(TypedDict):
    totalResults: int
    resultsPerPage: int


class YTSearchItemSnippet(TypedDict):
    publishedAt: str
    channelId: str
    title: str
    thumbnails: ThumbnailSnippet
    channelTitle: str
    publishTime: str


class YtSearchItem(TypedDict):
    id: SearchResultID
    snippet: YTSearchItemSnippet


class YTSearchListResponse(TypedDict):
    etag: str
    regionCode: str
    pageInfo: PageInfo
    items: list[YtSearchItem]