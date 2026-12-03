# Python imports
from typing import TypedDict

# Types
from app.type.parsed_YtApi import ParsedYtVideo, ParsedYtSearch

# Integration functions
from app.integration.youtube import client, extractors

# ============================================
# Type definition
class ParsedFetchedSearch(TypedDict):
    etag: str
    data: list[ParsedYtSearch] 


async def parsed_fetched_video(video_id: str) -> list[ParsedYtVideo]:
    """## Function
    Fetches a video by its ID from Youtube API then extracted necessary data."""

    fetched = await client.req_yt_video(video_id)
    
    return extractors.extract_yt_list_data(fetched)


async def parsed_fetched_searches(query: str, max_results: int) -> ParsedFetchedSearch:
    """## Function
    Fetches a Youtube video search results from Youtube API then extracted necessary data."""
    
    fetched = await client.req_yt_search(query, max_results)
    return {
        "etag": fetched["etag"],
        "data": extractors.extract_yt_search_data(fetched)
    }