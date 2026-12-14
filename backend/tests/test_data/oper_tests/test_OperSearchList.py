import pytest
from typing import List, Tuple

# Types
from app.type.yt_search_response import YtSearchItem
from app.type.thumnail_snippet import ThumbnailSnippet

from tests.test_data.oper_search_result import OperSearchList, ItemId
from tests.test_data.yt_search_result import yt_search_result

items = yt_search_result["items"]

@pytest.fixture
def search_list() -> OperSearchList:
    return OperSearchList()


def test_OperSearchList_attribs(search_list: OperSearchList):
    assert search_list.data == yt_search_result
    assert search_list.kind == "youtube#searchListResponse"
    assert search_list.page_info == yt_search_result["pageInfo"]
    assert search_list.items == yt_search_result["items"]
    assert search_list.items_len == len(yt_search_result["items"])


@pytest.mark.parametrize("id_or_idx, expected", [
    ("e25XlvKe1Wk", items[0]),
    ("E25XlvKe1Wk", None),
    (2, items[2]),
    (100, None),
])
def test_get_item(search_list: OperSearchList, id_or_idx: ItemId | int, expected: YtSearchItem | None): 
    assert search_list.get_item(id_or_idx)  == expected


@pytest.mark.parametrize("id_or_idx, expected", [
    ("e25XlvKe1Wk", items[0]["snippet"]["thumbnails"]),
    ("E25XlvKe1Wk", None),
    (2, items[2]["snippet"]["thumbnails"]),
    (100, None),
])
def test_get_thumbnails(search_list: OperSearchList, id_or_idx: ItemId | int, expected: ThumbnailSnippet | None):
    assert search_list.get_thumbnails(id_or_idx) == expected