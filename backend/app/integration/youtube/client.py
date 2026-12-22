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
    params: dict | None = None, 
    output: RequestOutput = "json"
) -> YTVideoListResponse | httpx.Response:
    passed_params: dict = params if params is not None else {}
    
    res_params = {
        "id": id if isinstance(id, str) else ",".join(id),
        "part": "snippet,contentDetails,statistics",
        "key": config.API_KEY,
        **passed_params
    }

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
    output: RequestOutput = "json"
) -> YTSearchListResponse | httpx.Response:
    if type(max_results) != int:
        raise TypeError("Max result must be an integer.")
    
    if (max_results < 1) or (max_results > 50):
        raise ValueError("Max result must be from 1 through 50.")

    stripped = f"{query}".strip()

    if (not query) or (not stripped):
        raise ValueError("Search query cannot be empty.")

    params = {
        "part": "snippet",
        "q": f"{stripped.lower()} karaoke",
        "type": "video",
        "maxResults": max_results,
        "key": config.API_KEY,
    }

    async with httpx.AsyncClient() as client:
        print('>> (req_yt_search): Called the YT `search.list` API')
        response = await client.get(
            url=f"{config.YOUTUBE_URL}/search",
            params=params
        )
        response.raise_for_status()
        return response.json() if output != "raw" else response