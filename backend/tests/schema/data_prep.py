# Python imports
from typing import TypedDict, List

# Types
from tests.integration.youtube.test_data import search_list_test_data
from tests.test_data.oper_vidList_results import OperVideoList
from app.type.parsed_YtApi import ParsedYtSearch, ParsedYtVideo
from app.schema.responses import VideoListResponse

# App files
from app.models import models
from app.integration.youtube.extractors import extract_yt_list_data
from app.utils.converters import duration_to_seconds

class PrepMapVidListResTestData(TypedDict):
    parsed_yt_search: List[ParsedYtSearch]
    parsed_yt_videos: List[ParsedYtVideo]
    video_models: List[models.Video]


class PrepMapVidListResExpected(TypedDict):
    parsed_yt_search: List[VideoListResponse]
    parsed_yt_videos: List[VideoListResponse]
    video_models: List[VideoListResponse]


class PrepMapVidListResData(TypedDict):
    test_data: PrepMapVidListResTestData
    expected: PrepMapVidListResExpected


def prep_map_vidlist_res_data() -> PrepMapVidListResData:
    test_data: PrepMapVidListResTestData = {
        "parsed_yt_search": search_list_test_data['expected_output'],
    }
    
    # ParsedYtVideo Types
    oper = OperVideoList()
    selected_yt_video_data = oper.get_response_data(include_idx=[7, 8, 9])
    test_data["parsed_yt_videos"] = extract_yt_list_data(selected_yt_video_data)

    # Video Model Types
    parsed_ytVid_data: List[models.Video] = []
    
    for idx in (3, 4, 5):
        parsed_ytVid_data.append(
            models.Video(
                video_id = oper.get_video_id(idx),
                title = oper.get_title(idx),
                channel_id = oper.get_channel_id(idx),
                thumbnail_url = oper.get_thumbnail_qlty(idx, 'default').get("url"),
                thumbnail_width = oper.get_thumbnail_qlty(idx, 'default').get("width"),
                thumbnail_height = oper.get_thumbnail_qlty(idx, 'default').get("height"),
                duration_sec = duration_to_seconds(oper.get_duration(idx)),
                channel=models.Channel(
                    name = oper.get_channel_title(idx)
                )
            )
        )

    test_data["video_models"] = parsed_ytVid_data

    return {
        "test_data": test_data,
        "expected": {
            "parsed_yt_search": [
                VideoListResponse(
                    video_id = "e25XlvKe1Wk",
                    video_title = "Sponge Cola - Kay Tagal Kitang Hinintay (Karaoke)",
                    channel_id = "UCRoAoGqqLuOIWztkcxUiYoA",
                    channel_title = "Mi Balmz Karaoke Tracks",
                    thumbnail_url = "https://i.ytimg.com/vi/e25XlvKe1Wk/hqdefault.jpg",
                    thumbnail_width = 480,
                    thumbnail_height = 360,
                    duration_sec = None,
                ),
                VideoListResponse(
                    video_id = "gfzb3lcZjRg",
                    video_title = "NAKAPAGTATAKA - Sponge Cola (HD Karaoke)",
                    channel_id = "UCutZyApGOjqhOS-pp7yAj4Q",
                    channel_title = "Atomic Karaoke... ",
                    thumbnail_url = "https://i.ytimg.com/vi/gfzb3lcZjRg/hqdefault.jpg",
                    thumbnail_width = 480,
                    thumbnail_height = 360,
                    duration_sec = None,
                ),
                VideoListResponse(
                    video_id = "ZD3qmtSZHTk",
                    video_title = "DI NA MABABAWI - Sponge Cola (KARAOKE Version)",
                    channel_id = "UCJ4_xcVtAkRhZ3eAEmI_r-Q",
                    channel_title = "KaraOcraze",
                    thumbnail_url = "https://i.ytimg.com/vi/ZD3qmtSZHTk/hqdefault.jpg",
                    thumbnail_width = 480,
                    thumbnail_height = 360,
                    duration_sec = None,
                )
            ],
            "parsed_yt_videos": [
                VideoListResponse(
                    video_id = "J3i8VAc_vYQ",
                    video_title = "PASUBALI - Sponge Cola (HD KARAOKE Version)",
                    channel_id = "UC-BjrRzAujV2glTNKcwEG0g",
                    channel_title = "RyScape STUDIO",
                    thumbnail_url = "https://i.ytimg.com/vi/J3i8VAc_vYQ/sddefault.jpg",
                    thumbnail_width = 640,
                    thumbnail_height = 480,
                    duration_sec = 312,
                ),
                VideoListResponse(
                    video_id = "NWe84SMmEqk",
                    video_title = "TULIRO - Sponge Cola (KARAOKE Version)",
                    channel_id = "UCJ4_xcVtAkRhZ3eAEmI_r-Q",
                    channel_title = "KaraOcraze",
                    thumbnail_url = "https://i.ytimg.com/vi/NWe84SMmEqk/sddefault.jpg",
                    thumbnail_width = 640,
                    thumbnail_height = 480,
                    duration_sec = 249,
                ),
                VideoListResponse(
                    video_id = "VjCOgLu-Buw",
                    video_title = "KAY TAGAL KITANG HININTAY - Sponge Cola (KARAOKE Version)",
                    channel_id = "UCJ4_xcVtAkRhZ3eAEmI_r-Q",
                    channel_title = "KaraOcraze",
                    thumbnail_url = "https://i.ytimg.com/vi/VjCOgLu-Buw/sddefault.jpg",
                    thumbnail_width = 640,
                    thumbnail_height = 480,
                    duration_sec = 309,
                ),
            ],
            "video_models": [
                VideoListResponse(
                    video_id = 'heG-2TnOiaY',
                    video_title = 'JEEPNEY - SPONGE COLA (karaoke version)',
                    channel_id = 'UCwU0jKwBA9pDysMi2uewNMw',
                    channel_title = 'My All Time Karaoke',
                    thumbnail_url = 'https://i.ytimg.com/vi/heG-2TnOiaY/default.jpg',
                    thumbnail_width = 120,
                    thumbnail_height = 90,
                    duration_sec = 336,
                ),
                VideoListResponse(
                    video_id = 'iufUQWidHM0',
                    video_title = 'CRAZY FOR YOU - SPONGE COLA (karaoke version)',
                    channel_id = 'UCwU0jKwBA9pDysMi2uewNMw',
                    channel_title = 'My All Time Karaoke',
                    thumbnail_url = 'https://i.ytimg.com/vi/iufUQWidHM0/default.jpg',
                    thumbnail_width = 120,
                    thumbnail_height = 90,
                    duration_sec = 237,
                ),
                VideoListResponse(
                    video_id = 'uZf59golNF0',
                    video_title = 'MAKAPILING KA - Sponge Cola (KARAOKE Version)',
                    channel_id = 'UCJ4_xcVtAkRhZ3eAEmI_r-Q',
                    channel_title = 'KaraOcraze',
                    thumbnail_url = 'https://i.ytimg.com/vi/uZf59golNF0/default.jpg',
                    thumbnail_width = 120,
                    thumbnail_height = 90,
                    duration_sec = 250,
                ),
            ],
        },
    }
