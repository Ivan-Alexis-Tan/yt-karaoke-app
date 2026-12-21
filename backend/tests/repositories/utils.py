# App files
from app.models import models
from tests.test_data.oper_vidList_results import OperVideoList


def mk_channels_ojb():
    oper = OperVideoList()

    return [
        models.Channel(
            channel_id = oper.get_channel_id("e25XlvKe1Wk"),
            name = oper.get_channel_title("e25XlvKe1Wk")
        ),
        models.Channel(
            channel_id = oper.get_channel_id("gfzb3lcZjRg"),
            name = oper.get_channel_title("gfzb3lcZjRg")
        )
    ]


def mk_videos_obj():
    oper = OperVideoList()
    
    return [
        oper.mk_video_model_obj("e25XlvKe1Wk"),
        oper.mk_video_model_obj("gfzb3lcZjRg"),
    ]