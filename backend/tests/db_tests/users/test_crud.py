# Python imports
from datetime import datetime
import pytest

# App files
from tests.db_tests.utils import get_user_by_auth_id


@pytest.mark.usefixtures("create_user")
def test_create_user(db_session):
    user = get_user_by_auth_id(db_session, "1234567890")

    assert user is not None
    assert user.auth_id == "1234567890"
    assert user.email == "testemail@gmail.com"
    assert user.name == "Test Username"
    assert user.created_at == datetime(2000, 1, 1)
    assert user.role == "USER"


def test_update_user(db_session, create_user):
    user = create_user
    user.name = "Updated Test Name"
    user.picture = "https://lh3.googleusercontent.com/a/somerandomstringshere"
    db_session.flush()

    updated_user = get_user_by_auth_id(db_session, "1234567890")
    assert updated_user is not None
    assert updated_user.name == "Updated Test Name"
    assert updated_user.picture == "https://lh3.googleusercontent.com/a/somerandomstringshere"


def test_delete_user(db_session, create_user):
    user = create_user
    assert user is not None

    db_session.delete(user)
    db_session.flush()

    deleted = get_user_by_auth_id(db_session, "1234567890")
    assert deleted is None

    with pytest.raises(AttributeError):
        assert deleted.name
