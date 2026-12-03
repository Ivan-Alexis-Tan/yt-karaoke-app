# Types
from app.type.parsed_YtApi import ParsedYtVideo

# Integration functions
from app.integration.youtube import client, extractors

async def parsed_fetched_video(video_id: str) -> list[ParsedYtVideo]:
    """## Function
    Fetches a video by its ID from Youtube then parsed"""
    fetched = await client.req_yt_video(video_id)
    
    return extractors.extract_yt_list_data(fetched)