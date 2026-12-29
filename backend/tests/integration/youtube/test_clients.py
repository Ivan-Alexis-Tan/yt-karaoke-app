# Python imports
from httpx import Response, HTTPStatusError
from pytest_httpx import HTTPXMock
from unittest.mock import ANY
import pytest

# App imports
from app.core.config import YOUTUBE_URL
from app.integration.youtube.client import req_yt_search, req_yt_video, RequestOutput
from tests.test_data.yt_video_list_result import spongecola_videos
from tests.test_data.oper_search_result import ItemId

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
        "videoEmbeddable": "true",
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
        "videoEmbeddable": "true",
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
        "videoEmbeddable": "true",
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

params_req_yt_video_valid: list[tuple[ItemId | list[ItemId, RequestOutput]]] = [
    ()
]

@pytest.mark.asyncio
@pytest.mark.parametrize("id", [
    ("e25XlvKe1Wk"),
    (["e25XlvKe1Wk", "gfzb3lcZjRg", "ZD3qmtSZHTk"]),
    ("  e25XlvKe1Wk   "),
    (["   e25XlvKe1Wk", "gfzb3lcZjRg    ", "    ZD3qmtSZHTk    "]),
])
async def test_req_yt_video_valid_params(httpx_mock: HTTPXMock, id: str | list[str]):
    # Preparing response param
    res_params = {
        "part": "snippet,contentDetails,statistics",
        "key": ANY,
    }

    if isinstance(id, list):
        stripped = []
        for item in id:
            stripped.append(item.strip())

        res_params["id"] = ",".join(stripped)
    else:
        res_params["id"] = id.strip()

    httpx_mock.add_response(
        method = "GET",
        status_code = 200,
        url = f"{YOUTUBE_URL}/videos",
        match_params = res_params,
    )

    # Sending request   
    yt_req: Response = await req_yt_video(id, "raw")

    # Assertion
    mock_req = httpx_mock.get_request()
    id_param = id.strip() if (type(id) == str) else ",".join(stripped)

    assert yt_req.status_code == 200
    assert mock_req.url.params.get("id") == id_param
    

@pytest.mark.asyncio
@pytest.mark.parametrize("id", [
    (123456789),
    ([123456789, 987654321]),
    (None),
    ([]),
])
async def test_req_yt_video_invalid_params(id: str | list[str | int] | int | None):
    if not id:
        with pytest.raises(ValueError, match="ID should be not empty."):
            assert await req_yt_video(id)

    elif (type(id) != str) or (not all(type(item) == str for item in id)):
        with pytest.raises(TypeError, match="ID must be either a string or list of strings."):
            assert await req_yt_video(id)


# uv run pytest -vv -s tests/integration/youtube/test_clients.py
