from app.type.thumnail_snippet import ThumbnailSnippetKeys
from app.type.yt_video_response import YTVideoListResponse

from tests.test_data.yt_video_list_result import spongecola_videos

class OperVideoList:
    def __init__(self):
        self.data = spongecola_videos
        self.items = spongecola_videos['items']


    def get_response_data(self, start: int = 0, end: int | None = None, include_idx: list[int] | None = None) -> YTVideoListResponse:
        """## Function
        Returns a response data of Youtube API with similar JSON structure.
        
        Prioritizes `include_idx` param if passed, completely ignores `start` and `end` if arguments are passed too."""
        
        item_len = len(self.data['items'])

        # Start param control
        if start > item_len:
            start = item_len - 1

        # End Param control and items output
        if include_idx is not None:
            # Prioritizes `include_idx` if passed, even either `start` and `end` or both was passed as well
            items = []
            for idx in include_idx:
                items.append(self.items[idx])
        elif not end:
            items = self.items[start:item_len]
        else:
            if end > item_len:
                end = item_len

            items = self.items[start:end]

        return {
            **self.data,
            "items": items,
            "pageInfo": {
                "totalResults": len(items),
                "resultsPerPage": 10
            }
        }
    

    def _get_snippet(self, id_or_idx: str | int):
        if isinstance(id_or_idx, int):
            return self.items[id_or_idx]['snippet']

        if isinstance(id_or_idx, str):          
            for item in self.items:
                if item['id'] == id_or_idx:
                    return item['snippet']


    def _get_thumbnails(self, id_or_idx: str | int):
        if isinstance(id_or_idx, int):
            return self.items[id_or_idx]['snippet']['thumbnails']

        if isinstance(id_or_idx, str):          
            for item in self.items:
                if item['id'] == id_or_idx:
                    return item['snippet']['thumbnails']


    def get_item(self, id_or_idx: str | int):
        if isinstance(id_or_idx, int):
            return self.items[id_or_idx]

        if isinstance(id_or_idx, str):          
            for item in self.items:
                if item['id'] == id_or_idx:
                    return item

        return None


    def get_video_id(self, idx: int):
        return self.items[idx]['id']


    def get_thumbnails(self, id_or_idx: str | int):
        return self._get_thumbnails(id_or_idx)


    def get_title(self, id_or_idx: str | int):
        snippet = self._get_snippet(id_or_idx)

        return snippet['title'] if snippet is not None else None


    def get_channel_id(self, id_or_idx: str | int):
        snippet = self._get_snippet(id_or_idx)

        return snippet['channelId'] if snippet is not None else None


    def get_channel_title(self, id_or_idx: str | int):
        snippet = self._get_snippet(id_or_idx)

        print(f"{snippet.get("channelTitle") = }")

        return snippet['channelTitle'] if snippet is not None else None


    def get_thumbnail_qlty(self, id_or_idx: str | int, quality: ThumbnailSnippetKeys):
        thumbnails = self._get_thumbnails(id_or_idx)

        return thumbnails[quality] if thumbnails is not None else None


    def get_duration(self, id_or_idx: str | int):
        if isinstance(id_or_idx, int):
            return self.items[id_or_idx]['contentDetails']['duration']

        if isinstance(id_or_idx, str):
            for item in self.items:
                if item['id'] == id_or_idx:
                    return item['contentDetails']['duration']