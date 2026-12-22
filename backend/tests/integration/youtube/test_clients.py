# Python imports
from httpx import Response, HTTPStatusError
from pytest_httpx import HTTPXMock
from unittest.mock import ANY
import pytest 

# App imports
from app.core.config import YOUTUBE_URL
from app.integration.youtube.client import req_yt_search
from tests.test_data.yt_video_list_result import spongecola_videos

@pytest.mark.asyncio
@pytest.mark.parametrize("query, max_result", [
    ('test query', 5),
    (" test query ", 5),
    ("Test Query", 5),
    ("TEST QUERY", 5),
    ("test query", 50),
])
async def test_req_yt_search_valid_params(httpx_mock: HTTPXMock, query: str, max_result: int):
    params = {
        "part": "snippet",
        "q": f"{query.strip().lower()} karaoke",
        "type": "video",
        "maxResults": f"{max_result}",
        "key": ANY,
    }

    httpx_mock.add_response(
        method = "GET",
        status_code = 200,
        url = f"{YOUTUBE_URL}/search",
        match_params = params,
        json = spongecola_videos,
    )

    # Response assertion
    res: Response = await req_yt_search(query, max_result, output="raw")
    assert res is not None
    assert res.status_code == 200

    # Request assertion
    req = httpx_mock.get_request()
    assert req.url.params.get("q") == f"{query.strip().lower()} karaoke"
    assert req.url.params.get("maxResults") == str(max_result)


@pytest.mark.asyncio
@pytest.mark.parametrize("query, max_result", [
    (None, 5),
    ("", 5),
    ("    ", 5),
    ("test query", -1),
    ("test query", 0),
    ("test query", 51),
    ("test query", None),
    ("test query", "2"),
])
async def test_req_yt_search_invalid_params(query: str, max_result: int):
    async def exe_error(error_type: type[Exception], match: str):
        with pytest.raises(error_type, match=match):
            await req_yt_search(query, max_result)

    # max_result param checks
    if type(max_result) != int:
        await exe_error(TypeError, "Max result must be an integer.")

    elif (max_result < 1) or (max_result > 50):
        await exe_error(ValueError, "Max result must be from 1 through 50.")

    # query param check
    elif (not query) or (not f"{query}".strip()):
        await exe_error(ValueError, "Search query cannot be empty.")

    else:
        with pytest.raises(HTTPStatusError):
            await req_yt_search(query, max_result)


@pytest.mark.asyncio
async def test_req_yt_search_200(httpx_mock: HTTPXMock):
    params = {
        "part": "snippet",
        "q": "sponge cola karaoke",
        "type": "video",
        "maxResults": "10",
        "key": ANY,
    }
    
    httpx_mock.add_response(
        method = "GET",
        status_code = 200,
        url = f"{YOUTUBE_URL}/search",
        match_params = params,
        json = spongecola_videos,
    )

    res: Response = await req_yt_search(
        query="sponge cola",
        max_results=10,
        output="raw"
    )

    assert res.status_code == 200
    assert res.is_success == True

    req = httpx_mock.get_request()
    assert req.url.params.get("q") == "sponge cola karaoke"


@pytest.mark.asyncio
async def test_req_yt_search_500(httpx_mock: HTTPXMock):
    params = {
        "part": "snippet",
        "q": "sponge cola karaoke",
        "type": "video",
        "maxResults": "10",
        "key": ANY,
    }
    
    httpx_mock.add_response(
        method = "GET",
        status_code = 500,
        url = f"{YOUTUBE_URL}/search",
        match_params = params,
        # json = spongecola_videos,
    )

    with pytest.raises(HTTPStatusError):
        await req_yt_search(
            query="sponge cola",
            max_results=10,
        )

# uv run pytest -vv -s tests/integration/youtube/test_clients.py
