# Python imports
from typing import Literal

# Types
from app.type.thumnail_snippet import ThumbnailSnippetKeys, YtThumbnailDict
from app.type.yt_video_response import YTVideoListResponse

# App files
from app.models import models
from app.utils.converters import duration_to_seconds
from tests.test_data.yt_video_list_result import spongecola_videos

VideoID = Literal[
    "e25XlvKe1Wk",
    "gfzb3lcZjRg",
    "ZD3qmtSZHTk",
    "heG-2TnOiaY",
    "iufUQWidHM0",
    "uZf59golNF0",
    "SQ7j9CKZByU",
    "J3i8VAc_vYQ",
    "NWe84SMmEqk",
    "VjCOgLu-Buw",
]

ChannelID = Literal[
    "UCRoAoGqqLuOIWztkcxUiYoA",
    "UCutZyApGOjqhOS-pp7yAj4Q",
    "UCJ4_xcVtAkRhZ3eAEmI_r-Q",
    "UCwU0jKwBA9pDysMi2uewNMw",
    "UC3LhPivZFKC3LTMA_Wq7cXQ",
    "UC-BjrRzAujV2glTNKcwEG0g",
]

channel_ids = (
    "UCRoAoGqqLuOIWztkcxUiYoA",
    "UCutZyApGOjqhOS-pp7yAj4Q",
    "UCJ4_xcVtAkRhZ3eAEmI_r-Q",
    "UCwU0jKwBA9pDysMi2uewNMw",
    "UC3LhPivZFKC3LTMA_Wq7cXQ",
    "UC-BjrRzAujV2glTNKcwEG0g",
)

DurationFormat = Literal["seconds", "ISO8601"]

class OperVideoList:
    def __init__(self):
        self.data = spongecola_videos
        self.items = spongecola_videos['items']
        self.item_len = len(spongecola_videos['items'])
        self.kind = spongecola_videos['kind']
        self.page_info = spongecola_videos['pageInfo']


    def get_response_data(self, start: int = 0, end: int | None = None, include_idx: list[int] | None = None) -> YTVideoListResponse:
        """## Function
        Returns a response data of Youtube API with similar JSON structure.
        
        Prioritizes `include_idx` param if passed, completely ignores `start` and `end` if arguments are passed too."""
        
        # Start param control
        if start > self.item_len:
            start = self.item_len - 1

        # End Param control and items output
        if include_idx is not None:
            # Prioritizes `include_idx` if passed, even either `start` and `end` or both was passed as well
            items = []
            for idx in include_idx:
                items.append(self.items[idx])
        elif end is None:
            items = self.items[start:self.item_len]
        else:
            end = min(end, self.item_len)
            items = self.items[start:end]

        return {
            **self.data,
            "items": items,
            "pageInfo": {
                "totalResults": len(items),
                "resultsPerPage": 10
            }
        }


    def get_item(self, id_or_idx: VideoID | int):
        if isinstance(id_or_idx, int):
            if 0 > id_or_idx or id_or_idx >= len(self.items):
                return None
            
            return self.items[id_or_idx]

        if isinstance(id_or_idx, str):
            for item in self.items:
                if item['id'] == id_or_idx:
                    return item

        return None


    def get_video_id(self, idx: int):
        item = self.get_item(idx)
        
        return item['id'] if item is not None else None


    def get_thumbnails(self, id_or_idx: VideoID | int):
        item = self.get_item(id_or_idx)
        
        return item['snippet']['thumbnails'] if item is not None else None


    def get_title(self, id_or_idx: VideoID | int):
        item = self.get_item(id_or_idx)

        return item['snippet']['title'] if item is not None else None


    def get_channel_id(self, id_or_idx: VideoID | int):
        item = self.get_item(id_or_idx)

        return item['snippet']['channelId'] if item is not None else None


    def get_channel_title(self, id_or_idx: VideoID | int):
        item = self.get_item(id_or_idx)

        return item["snippet"]['channelTitle'] if item is not None else None


    def get_thumbnail_qlty(self, id_or_idx: VideoID | int, quality: ThumbnailSnippetKeys) -> YtThumbnailDict | None:
        item = self.get_item(id_or_idx)

        return item['snippet']['thumbnails'].get(quality) if item is not None else None


    def get_duration(self, id_or_idx: VideoID | int, frmt: DurationFormat = "ISO8601"):
        item = self.get_item(id_or_idx)

        if not item:
            return None

        duration = item['contentDetails']['duration']

        if frmt == "seconds":
            return duration_to_seconds(duration)

        return duration


    def get_videos_by_ch_id(self, channel_id: ChannelID):
        if channel_id not in channel_ids:
            return None

        videos = []

        for item in self.items:
            item_ch_id = item["snippet"]["channelId"]

            if item_ch_id == channel_id:
                videos.append(item)

        return videos if len(videos) > 0 else None


    def mk_video_model_obj(self, id_or_idx: VideoID | int, thumbnail_qlty: ThumbnailSnippetKeys = "default"):
        if not self.get_item(id_or_idx):
            raise ValueError("Can't find video ID or index.")

        thumbnail = self.get_thumbnail_qlty(id_or_idx, thumbnail_qlty)
        ch_id = self.get_channel_id(id_or_idx)

        return models.Video(
            video_id = self.get_video_id(id_or_idx),
            title = self.get_title(id_or_idx),
            channel_id = ch_id,
            thumbnail_url = thumbnail.get("url"),
            thumbnail_width = thumbnail.get("width"),
            thumbnail_height = thumbnail.get("height"),
            duration_sec = self.get_duration(id_or_idx, frmt="seconds"),
            channel = models.Channel(
                channel_id = ch_id,
                name = self.get_channel_title(id_or_idx),
            ),
        )