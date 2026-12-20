# Python imports
import pytest

# Types
from app.type.yt_video_response import YTVideoListResponse, YtVideoItem
from app.type.thumnail_snippet import ThumbnailSnippet, ThumbnailSnippetKeys, YtThumbnailDict

# App files
from tests.test_data.oper_vidList_results import OperVideoList, ChannelID
from tests.test_data.yt_video_list_result import spongecola_videos

items = spongecola_videos["items"]

@pytest.fixture
def oper() -> OperVideoList:
    return OperVideoList()


def test_OperVideoList_attribs(oper: OperVideoList):
    assert oper.data == spongecola_videos
    assert oper.items == spongecola_videos["items"]
    assert oper.item_len == len(spongecola_videos["items"])
    assert oper.kind == spongecola_videos["kind"]
    assert oper.page_info == spongecola_videos["pageInfo"]


@pytest.mark.parametrize("start, end, include_idx, expected", [
    (0, None, None, spongecola_videos),
    (7, None, None, {
        **spongecola_videos,
        "items": items[7:len(items)],
        "pageInfo": {
            "totalResults": len(items) - 7,
            "resultsPerPage": len(items)
        }
    }),
    (6, 7, None, {
        **spongecola_videos,
        "items": items[6:7],
        "pageInfo": {
            "totalResults": 7 - 6,
            "resultsPerPage": len(items)
        }
    }),
    (15, None, None, {
        **spongecola_videos,
        "items": items[len(items) - 1:len(items)],
        "pageInfo": {
            "totalResults": 1,
            "resultsPerPage": len(items)
        }
    }),
    (14, 15, None, {
        **spongecola_videos,
        "items": items[len(items) - 1:len(items)],
        "pageInfo": {
            "totalResults": 1,
            "resultsPerPage": len(items)
        }
    }),
    (0, None, [1, 3, 5], {
        **spongecola_videos,
        "items": items[1:6:2],
        "pageInfo": {
            "totalResults": 3,
            "resultsPerPage": len(items)
        }
    }),
    (2, None, [2, 5, 6, 9], {
        **spongecola_videos,
        "items": [items[idx] for idx in [2, 5, 6, 9]],
        "pageInfo": {
            "totalResults": 4,
            "resultsPerPage": len(items)
        }
    }),
    (0, 5, [0, 3, 4, 8], {
        **spongecola_videos,
        "items": [items[idx] for idx in [0, 3, 4, 8]],
        "pageInfo": {
            "totalResults": 4,
            "resultsPerPage": len(items)
        }
    }),
])
def test_get_response_data(
    oper: OperVideoList, 
    start: int, 
    end: int | None, 
    include_idx: list[int] | None,
    expected: YTVideoListResponse
):
    assert oper.get_response_data(start, end, include_idx) == expected


@pytest.mark.parametrize("id_or_idx, expected", [
    (5, items[5]),
    ("e25XlvKe1Wk", items[0]),
    ("A25XlvKe1Wk", None),
    (-1, None),
    (100, None),
])
def test_get_item(oper: OperVideoList, id_or_idx: str | int, expected: YtVideoItem | None):
    assert oper.get_item(id_or_idx) == expected


@pytest.mark.parametrize("id, expected", [(0, "e25XlvKe1Wk"), (-1, None), (100, None)])
def test_get_video_id(oper: OperVideoList, id: int, expected: str | None):
    assert oper.get_video_id(id) == expected


@pytest.mark.parametrize("id_or_idx, expected", [
    (5, items[5]["snippet"]["thumbnails"]),
    ("e25XlvKe1Wk", items[0]["snippet"]["thumbnails"]),
    ("A25XlvKe1Wk", None),
    (-1, None),
    (100, None),
])
def test_get_thumbnails(oper: OperVideoList,  id_or_idx: str | int, expected: ThumbnailSnippet | None):
    assert oper.get_thumbnails(id_or_idx) == expected


@pytest.mark.parametrize("id_or_idx, expected", [
    (5, items[5]["snippet"]["title"]),
    ("e25XlvKe1Wk", items[0]["snippet"]["title"]),
    ("A25XlvKe1Wk", None),
    (-1, None),
    (100, None),
])
def test_get_title(oper: OperVideoList, id_or_idx: str | int, expected: str | None):
    assert oper.get_title(id_or_idx) == expected


@pytest.mark.parametrize("id_or_idx, expected", [
    (5, items[5]["snippet"]["channelId"]),
    ("e25XlvKe1Wk", items[0]["snippet"]["channelId"]),
    ("A25XlvKe1Wk", None),
    (-1, None),
    (100, None),
])
def test_get_channel_id(oper: OperVideoList, id_or_idx: str | int, expected: str | None):
    assert oper.get_channel_id(id_or_idx) == expected


@pytest.mark.parametrize("id_or_idx, expected", [
    (5, items[5]["snippet"]["channelTitle"]),
    ("e25XlvKe1Wk", items[0]["snippet"]["channelTitle"]),
    ("A25XlvKe1Wk", None),
    (-1, None),
    (100, None),
])
def test_get_channel_title(oper: OperVideoList, id_or_idx: str | int, expected: str | None):
    assert oper.get_channel_title(id_or_idx) == expected


get_thumbnail_qly_params: list[tuple[str | int, ThumbnailSnippetKeys, YtThumbnailDict | None]] = [
    (1, "default", items[1]["snippet"]["thumbnails"]["default"]),
    (1, "medium", items[1]["snippet"]["thumbnails"]["medium"]),
    (1, "standard", items[1]["snippet"]["thumbnails"]["standard"]),
    (1, "high", items[1]["snippet"]["thumbnails"]["high"]),
    ("gfzb3lcZjRg", "default", items[1]["snippet"]["thumbnails"]["default"]),
    ("gfzb3lcZjRg", "medium", items[1]["snippet"]["thumbnails"]["medium"]),
    ("gfzb3lcZjRg", "standard", items[1]["snippet"]["thumbnails"]["standard"]),
    ("gfzb3lcZjRg", "high", items[1]["snippet"]["thumbnails"]["high"]),
    ("Afzb3lcZjRg", "default", None),
    (-1, "default", None),
    (100, "default", None),
]

@pytest.mark.parametrize("id_or_idx, quality, expected", get_thumbnail_qly_params)
def test_get_thumbnail_qlty(
    oper: OperVideoList, 
    id_or_idx: str | int, 
    quality: ThumbnailSnippetKeys, 
    expected: YtThumbnailDict | None
):
    assert oper.get_thumbnail_qlty(id_or_idx, quality) == expected


@pytest.mark.parametrize("id_or_idx, expected", [
    (5, "PT4M10S"),             # channel_id of uZf59golNF0
    ("e25XlvKe1Wk", "PT4M55S"),
    ("A25XlvKe1Wk", None),
    (-1, None),
    (100, None),
])
def test_get_duration_ISO8601_frmt(oper: OperVideoList, id_or_idx: str | int, expected: str | None):
    assert oper.get_duration(id_or_idx) == expected


@pytest.mark.parametrize("id_or_idx, expected", [
    (5, 250),                   # channel_id of uZf59golNF0
    ("e25XlvKe1Wk", 295),
    ("A25XlvKe1Wk", None),
    (-1, None),
    (100, None),
])
def test_get_duration_sec_frmt(oper: OperVideoList, id_or_idx: str | int, expected: int | None):
    assert oper.get_duration(id_or_idx, frmt="seconds") == expected

@pytest.mark.parametrize("channel_id, expected", [
    ("UCJ4_xcVtAkRhZ3eAEmI_r-Q", [
        OperVideoList().get_item("ZD3qmtSZHTk"),
        OperVideoList().get_item("uZf59golNF0"),
        OperVideoList().get_item("NWe84SMmEqk"),
        OperVideoList().get_item("VjCOgLu-Buw"),
    ]),
    ("UCRoAoGqqLuOIWztkcxUiYoA", [OperVideoList().get_item("e25XlvKe1Wk")]),
    ("UCJ4_xcVtAkRhZ3eAEmI_x-Z", None)
])
def test_get_videos_by_ch_id(oper: OperVideoList, channel_id: str, expected: None | list[YtVideoItem]):
    assert oper.get_videos_by_ch_id(channel_id) == expected