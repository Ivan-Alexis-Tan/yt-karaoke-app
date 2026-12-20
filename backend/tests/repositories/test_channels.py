import pytest

from app.repositories.channels import channels_are_in_db, not_in_channels_db
from tests.repositories.fxtrs_and_preps import create_channel

@pytest.mark.usefixtures("create_channel")
@pytest.mark.parametrize("id", [
    ["UCRoAoGqqLuOIWztkcxUiYoA"], 
    ["UCutZyApGOjqhOS-pp7yAj4Q"],
    ["UCJ4_xcVtAkRhZ3eAEmI_r-Q"],
    None,
    ["UCRoAoGqqLuOIWztkcxUiYoA", "UCutZyApGOjqhOS-pp7yAj4Q","UCJ4_xcVtAkRhZ3eAEmI_r-Q"],
    [],
])
def test_channels_are_in_db(db_session, id: str | list[str] | None):
    channels = channels_are_in_db(id, db_session)
    
    if not id:
        assert channels is None

    elif id == ["UCJ4_xcVtAkRhZ3eAEmI_r-Q"]:
        assert channels == []
    
    elif id == ["UCRoAoGqqLuOIWztkcxUiYoA", "UCutZyApGOjqhOS-pp7yAj4Q","UCJ4_xcVtAkRhZ3eAEmI_r-Q"]:
        assert [channel.channel_id for channel in channels] == ["UCRoAoGqqLuOIWztkcxUiYoA", "UCutZyApGOjqhOS-pp7yAj4Q"]
    
    else:
        assert [channel.channel_id for channel in channels] == id


@pytest.mark.usefixtures("create_channel")
@pytest.mark.parametrize("ids", [
    ["UCRoAoGqqLuOIWztkcxUiYoA"], 
    ["UCutZyApGOjqhOS-pp7yAj4Q"],
    ["UCJ4_xcVtAkRhZ3eAEmI_r-Q"],
    None,
    ["UCRoAoGqqLuOIWztkcxUiYoA", "UCutZyApGOjqhOS-pp7yAj4Q","UCJ4_xcVtAkRhZ3eAEmI_r-Q"],
    [],
])
def test_not_in_channels_db(db_session, ids: list[str] | None):
    not_in_db = not_in_channels_db(ids, db_session)

    if (not ids) or (ids == ["UCJ4_xcVtAkRhZ3eAEmI_r-Q"]):
        assert not_in_db is None
    
    elif ids == ["UCRoAoGqqLuOIWztkcxUiYoA", "UCutZyApGOjqhOS-pp7yAj4Q","UCJ4_xcVtAkRhZ3eAEmI_r-Q"]:
        assert not_in_db == ["UCJ4_xcVtAkRhZ3eAEmI_r-Q"]
    
    else:
        assert not_in_db == []


