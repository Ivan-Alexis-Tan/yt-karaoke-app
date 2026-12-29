# Python imports
from typing import Literal
import httpx

# Types
from app.type.yt_search_response import YTSearchListResponse
from app.type.yt_video_response import YTVideoListResponse

# App imports
from app.core import config


RequestOutput = Literal["json", "raw"]

async def req_yt_video(
    id: str | list[str], 
    output: RequestOutput = "json"
) -> YTVideoListResponse | httpx.Response:
    """## Function
    Requests Youtube API to query a video by its ID.

    1. Arguments are validated first.
    2. Trims strings with white spaces.
    3. Accepts either string or list of strings.
    4. Requests to YT `video.list` endpoint.
    
    ## Returns
    Specific video that matches the unique ID passed."""

    res_params = {
        "part": "snippet,contentDetails,statistics",
        "key": config.API_KEY,
    }
    
    # Args Validation and preperation/processing
    if not id:
        raise ValueError("ID should be not empty.")
    
    elif type(id) == str:
        passed_id = f"{id}".strip()

        if not passed_id:
            raise ValueError("ID should be not empty.")

        res_params["id"] = passed_id

    elif isinstance(id, list) and all(type(item) == str for item in id):
        stripped_list: list[str] = []
        
        for string in id:
            stripped_list.append(string.strip())

        res_params["id"] = ",".join(stripped_list)
        
    else:
        raise TypeError("ID must be either a string or list of strings.")

    # API Request Function
    async with httpx.AsyncClient() as client:
        print(">> (req_yt_video): Called the YT `video.list` endpoint")

        response = await client.get(
            url=f"{config.YOUTUBE_URL}/videos",
            params=res_params
        )
        response.raise_for_status()
        return response.json() if output != "raw" else response


async def req_yt_search(
    query: str, 
    max_results: int = 20, 
    output: RequestOutput = "json",
) -> YTSearchListResponse | httpx.Response:
    """## Function
    Requests Youtube API for metadata results of searching a video title.

    1. Trims possible white spaces on the string or list of strings.
    2. Validates arguments passed.
    3. Calls YT `search.list` API
    
    ## Returns
    Videos of related to the search query."""
    
    # Param validation and processing
    if type(max_results) != int:
        raise TypeError("Max result must be an integer.")
    
    if (max_results < 1) or (max_results > 50):
        raise ValueError("Max result must be from 1 through 50.")

    stripped = f"{query}".strip()

    if (not query) or (not stripped):
        raise ValueError("Search query cannot be empty.")

    # Request Params
    params = {
        "part": "snippet",
        "q": f"{stripped.lower()} karaoke",
        "type": "video",
        "maxResults": max_results,
        "key": config.API_KEY,
        "videoEmbeddable": "true",
    }

    async with httpx.AsyncClient() as client:
        print('>> (req_yt_search): Called the YT `search.list` API')
        response = await client.get(
            url=f"{config.YOUTUBE_URL}/search",
            params=params
        )
        response.raise_for_status()
        return response.json() if output != "raw" else response