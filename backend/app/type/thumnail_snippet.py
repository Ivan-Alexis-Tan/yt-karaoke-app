from typing import TypedDict, Literal

class YtThumbnailDict(TypedDict):
    url: str
    width: int
    height: int


class ThumbnailSnippet(TypedDict):
    default: YtThumbnailDict
    medium: YtThumbnailDict | None
    standard: YtThumbnailDict | None
    high: YtThumbnailDict | None


type ThumbnailSnippetKeys = Literal["default", "medium", "standard", "high"]