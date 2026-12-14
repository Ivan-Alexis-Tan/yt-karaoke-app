from app.type.parsed_YtApi import ParsedYtSearch, ParsedYtVideo
from app.type.yt_search_response import YTSearchListResponse, YtSearchItem
from app.type.yt_video_response import YTVideoListResponse

from app.utils.converters import duration_to_seconds

def extract_thumbnail(yt_item: YtSearchItem):
    """## Function
    Extracts thumbnail metadata from Youtube API response data."""

    thumbnails = yt_item["snippet"]["thumbnails"]
    qualities = thumbnails.keys()

    # Thumbnail key guard
    if "standard" in qualities:
        return thumbnails["standard"]
    elif "high" in qualities:
        return thumbnails["high"]
    elif "medium" in qualities:
        return thumbnails["medium"]
    else:
        return thumbnails["default"]
    

def extract_yt_search_data(data: YTSearchListResponse) -> list[ParsedYtSearch]:
    """Extracting Youtube search response API's necessary data.
    - API results could be from youtube search."""

    if data["kind"] != "youtube#searchListResponse":
        raise ValueError("Must pass a 'youtube#searchListResponse' kind.")
    
    parsed = []
    items = data["items"]

    for idx, item in enumerate(items, start=1):
        snippet = item["snippet"]

        thumbnail = extract_thumbnail(item)

        data: ParsedYtSearch = {
            "position": idx,
            "video_id": item["id"]["videoId"],
            "video_title": snippet["title"],
            "channel_id": snippet["channelId"],
            "channel_title": snippet["channelTitle"],
            "thumbnail_url": thumbnail["url"],
            "thumbnail_width": thumbnail["width"],
            "thumbnail_height": thumbnail["height"],
        }

        parsed.append(data)

    return parsed


def extract_yt_list_data(video_list: YTVideoListResponse) -> list[ParsedYtVideo] | None:
    """## Function
    Extracting Yotube list response API's necessary data.
    - API results could be from searching youtube video by its ID."""

    if video_list["kind"] != "youtube#videoListResponse":
        raise ValueError("Must pass a 'youtube#videoListResponse' kind.")
    
    parsed_list = []

    for video in video_list["items"]:
        snippet = video["snippet"]

        thumbnail = extract_thumbnail(video)

        duration = video["contentDetails"]["duration"]
        statistics = video["statistics"]

        snippet_keys = snippet.keys()
        statistics_keys = statistics.keys()

        # Parsing and Appending YT video list response API
        parsed_list.append({
            "video_id": video["id"],
            "video_title": snippet["title"],
            "thumbnail_url": thumbnail["url"],
            "thumbnail_width": thumbnail["width"],
            "thumbnail_height": thumbnail["height"],
            "channel_id": snippet['channelId'],
            "channel_title": snippet["channelTitle"],
            "duration_sec": duration_to_seconds(duration),
            "tags": snippet["tags"] if "tags" in snippet_keys else [],
            "category_id": snippet["categoryId"] if "categoryId" in snippet_keys else None,
            "statistics": {
                "view_count": statistics["viewCount"] if "viewCount" in statistics_keys else None,
                "like_count": statistics["likeCount"] if "likeCount" in statistics_keys else None,
                "comment_count": statistics["commentCount"] if "commentCount" in statistics_keys else None,
            }
        })

    return parsed_list