from typing import TypedDict, Literal

YtVideoListKind = Literal["youtube#videoListResponse"]
YtSearchListKind = Literal["youtube#searchListResponse"]
YtVideoKind = Literal["youtube#video"]

class YtResponseKind(TypedDict):
    video_list: YtVideoListKind
    search_list: YtSearchListKind
    video: YtVideoKind