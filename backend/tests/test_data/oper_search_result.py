# Youtube Search Result
from tests.test_data.yt_search_result import yt_search_result

def get_item_by_id(video_id: str):
    items = yt_search_result['items']

    for item in items:
        if item['id']['videoId'] == video_id:
            return item


def get_item_thumbnails(item_no: int):
    items = yt_search_result['items']

    return items[item_no]['snippet']['thumbnails']


def get_item_snippet(item_no: int):
    return yt_search_result['items'][item_no]


# def pick_thumbnail_res(item_no: int, quality: list[ThumbnailSnippetKeys]):
#     item = yt_search_result['items'][item_no]
#     thumbnails = item['snippet']['thumbnails']

#     picked = {}
#     for qual, data in thumbnails.items():
#         if qual in quality:
#             print(f"{qual = }")
#             picked[qual] = data
    
#     return picked


# def omit_thumbnail_res(item_no: int, quality: list[ThumbnailSnippetKeys]):
#     item = yt_search_result['items'][item_no]
#     thumbnails = item['snippet']['thumbnails']

#     picked = {}
#     for qual, data in thumbnails.items():
#         if qual not in quality:
#             picked[qual] = data
    
#     return picked