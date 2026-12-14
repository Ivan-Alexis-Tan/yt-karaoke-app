from typing import Literal

# Youtube Search Result
from tests.test_data.yt_search_result import yt_search_result

item_id_literals = Literal[
    "e25XlvKe1Wk",
    "gfzb3lcZjRg",
    "ZD3qmtSZHTk",
    "heG-2TnOiaY",
    "J3i8VAc_vYQ",
    "uZf59golNF0",
    "iufUQWidHM0",
    "SQ7j9CKZByU",
    "VjCOgLu-Buw",
    "NWe84SMmEqk",
]

item_ids = (
    "e25XlvKe1Wk",
    "gfzb3lcZjRg",
    "ZD3qmtSZHTk",
    "heG-2TnOiaY",
    "J3i8VAc_vYQ",
    "uZf59golNF0",
    "iufUQWidHM0",
    "SQ7j9CKZByU",
    "VjCOgLu-Buw",
    "NWe84SMmEqk",
)


class OperSearchList:
    def __init__(self):
        self.data = yt_search_result
        self.kind = yt_search_result["kind"]
        self.page_info = yt_search_result["pageInfo"]
        self.items = yt_search_result['items']
        self.items_len = len(yt_search_result['items'])
        self.item_ids = item_ids


    def get_item(self, id_or_idx: item_id_literals | int):
        if isinstance(id_or_idx, int):
            if id_or_idx >= self.items_len:
                return None
            
            return self.items[id_or_idx]

        if isinstance(id_or_idx, str):
            for item in self.items:
                if item['id'] == id_or_idx:
                    return item


    def get_item_ids(self):
        return self.item_ids


    def get_thumbnails(self, id_or_idx: str | int):
        item = self.get_items(id_or_idx)
        
        return item['snippet']['thumbnails'] if item is not None else None