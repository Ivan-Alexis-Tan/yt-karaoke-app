from typing import TypedDict

from app.type.thumnail_snippet import ThumbnailSnippet

class VideoStatistics(TypedDict):
    viewCount: str
    likeCount: str | None
    favoriteCount: str | None
    commentCount: str | None


class VideoContentDetails(TypedDict):
    duration: str
    definition: str


class YTVideoItemSnippet(TypedDict):
    publishedAt: str
    channelId: str
    title: str
    thumbnails: ThumbnailSnippet
    channelTitle: str
    tags: list[str]
    categoryId: str
    publishTime: str
    

class YtVideoItem(TypedDict):
    id: str
    snippet: YTVideoItemSnippet
    contentDetails: VideoContentDetails
    statistics: VideoStatistics


class VideoListPageInfo(TypedDict):
    totalResults: int
    resultsPerPage: int


class YTVideoListResponse(TypedDict):
    etag: str
    items: list[YtVideoItem]
    pageInfo: VideoListPageInfo