# Python imports
from typing import TypedDict, Union, Dict

# Types
from app.type.thumnail_snippet import YtThumbnailDict
from app.type.yt_search_response import YtSearchItem
from tests.test_data.types import YtSearchListTestData

# App files
from tests.test_data.oper_search_result import OperSearchList
from tests.test_data.oper_vidList_results import OperVideoList

oper = OperSearchList()

search_list_test_data: YtSearchListTestData = {
    "sample_data": {
        **oper.data,
        "items": oper.items[:3],
    },

    "expected_output": [
        {
            "position": 1,
            "video_id": 'e25XlvKe1Wk',
            "video_title": 'Sponge Cola - Kay Tagal Kitang Hinintay (Karaoke)', 
            "channel_id": 'UCRoAoGqqLuOIWztkcxUiYoA', 
            "channel_title": 'Mi Balmz Karaoke Tracks',
            "thumbnail_url": 'https://i.ytimg.com/vi/e25XlvKe1Wk/hqdefault.jpg',
            "thumbnail_width": 480,
            "thumbnail_height": 360,
        },
        {
            "position": 2,
            "video_id": 'gfzb3lcZjRg',
            "video_title": 'NAKAPAGTATAKA - Sponge Cola (HD Karaoke)',
            "channel_id": 'UCutZyApGOjqhOS-pp7yAj4Q',
            "channel_title": 'Atomic Karaoke... ', 
            "thumbnail_url": 'https://i.ytimg.com/vi/gfzb3lcZjRg/hqdefault.jpg',
            "thumbnail_width": 480,
            "thumbnail_height": 360,
        },
        {
            "position": 3,
            "video_id": 'ZD3qmtSZHTk',
            "video_title": 'DI NA MABABAWI - Sponge Cola (KARAOKE Version)',
            "channel_id": 'UCJ4_xcVtAkRhZ3eAEmI_r-Q',
            "channel_title": 'KaraOcraze', 
            "thumbnail_url": 'https://i.ytimg.com/vi/ZD3qmtSZHTk/hqdefault.jpg',
            "thumbnail_width": 480,
            "thumbnail_height": 360,
        },
    ]
}

class DataAndExpectedOutput(TypedDict):
    test_data: YtSearchItem
    expected: YtThumbnailDict


class ThumbnailKeyGuardParam(TypedDict):
    complete: DataAndExpectedOutput
    no_high: DataAndExpectedOutput
    medium_and_default: DataAndExpectedOutput
    only_default: DataAndExpectedOutput
    no_standard: DataAndExpectedOutput


def thumbnail_key_guard_params() -> ThumbnailKeyGuardParam:
    oper = OperVideoList()

    videos: Dict[int, Union[YtSearchItem, None]] = {
        1: oper.get_item("e25XlvKe1Wk"),
        2: oper.get_item("gfzb3lcZjRg"),
        3: oper.get_item("ZD3qmtSZHTk"),
        4: oper.get_item("heG-2TnOiaY"),
        5: oper.get_item("J3i8VAc_vYQ"),
    }
    
    return {
        "complete": {
            "test_data": {
                **videos[1],
                "snippet": {
                    **videos[1]['snippet'],
                    'thumbnails': {
                        'default': {'url': 'https://i.ytimg.com/vi/e25XlvKe1Wk/default.jpg', 'width': 120, 'height': 90}, 
                        'medium': {'url': 'https://i.ytimg.com/vi/e25XlvKe1Wk/mqdefault.jpg', 'width': 320, 'height': 180}, 
                        'standard': {'url': 'https://i.ytimg.com/vi/e25XlvKe1Wk/hqdefault.jpg', 'width': 640, 'height': 480},
                        'high': {'url': 'https://i.ytimg.com/vi/e25XlvKe1Wk/hqdefault.jpg', 'width': 480, 'height': 360}
                    },
                },
            },
            "expected": {'url': 'https://i.ytimg.com/vi/e25XlvKe1Wk/hqdefault.jpg', 'width': 640, 'height': 480},
        },
        "no_high": {
            "test_data": {
                **videos[2],
                "snippet": {
                    **videos[2]['snippet'],
                    'thumbnails': {
                        'default': {'url': 'https://i.ytimg.com/vi/gfzb3lcZjRg/default.jpg', 'width': 120, 'height': 90}, 
                        'medium': {'url': 'https://i.ytimg.com/vi/gfzb3lcZjRg/mqdefault.jpg', 'width': 320, 'height': 180}, 
                        'standard': {'url': 'https://i.ytimg.com/vi/gfzb3lcZjRg/hqdefault.jpg', 'width': 640, 'height': 480},
                    },
                },
            },
            "expected": {'url': 'https://i.ytimg.com/vi/gfzb3lcZjRg/hqdefault.jpg', 'width': 640, 'height': 480},
        },
        "medium_and_default": {
            "test_data": {
                **videos[3],
                "snippet": {
                    **videos[3]['snippet'],
                    'thumbnails': {
                        'default': {'url': 'https://i.ytimg.com/vi/ZD3qmtSZHTk/default.jpg', 'width': 120, 'height': 90}, 
                        'medium': {'url': 'https://i.ytimg.com/vi/ZD3qmtSZHTk/mqdefault.jpg', 'width': 320, 'height': 180}, 
                    },
                },
            },
            "expected": {'url': 'https://i.ytimg.com/vi/ZD3qmtSZHTk/mqdefault.jpg', 'width': 320, 'height': 180},
        },
        "only_default": {
            "test_data": {
                **videos[4],
                "snippet": {
                    **videos[4]['snippet'],
                    'thumbnails': {
                        'default': { 'url': 'https://i.ytimg.com/vi/heG-2TnOiaY/default.jpg', 'width': 120, 'height': 90}, 
                    },
                },
            },
            "expected": { 'url': 'https://i.ytimg.com/vi/heG-2TnOiaY/default.jpg', 'width': 120, 'height': 90}, 
        },
        "no_standard": {
            "test_data": {
                **videos[5],
                "snippet": {
                    **videos[5]['snippet'],
                    'thumbnails': {
                        'default': {'url': 'https://i.ytimg.com/vi/J3i8VAc_vYQ/default.jpg', 'width': 120, 'height': 90}, 
                        'medium': {'url': 'https://i.ytimg.com/vi/J3i8VAc_vYQ/mqdefault.jpg', 'width': 320, 'height': 180}, 
                        'high': {'url': 'https://i.ytimg.com/vi/J3i8VAc_vYQ/hqdefault.jpg', 'width': 480, 'height': 360}
                    },
                }
            },
            "expected": {'url': 'https://i.ytimg.com/vi/J3i8VAc_vYQ/hqdefault.jpg', 'width': 480, 'height': 360}
        },
    }