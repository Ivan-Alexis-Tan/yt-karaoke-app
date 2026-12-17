import pytest
from sqlalchemy.exc import DataError, IntegrityError
from datetime import datetime
from typing import Literal

from app.models import models
from tests.db_tests.users.test_crud import create_user

def test_ok_str50_provider(create_user):
    user = create_user

    assert user is not None
    assert len(user.provider) <= 50
    assert user.provider == "google"
 

def test_error_str50_provider(db_session):
    user = models.User(
        auth_id = "1234567890",
        provider = "google" * 10,
        email = "testemail@gmail.com",
        name = "Test Username",
        picture = None,
        created_at = datetime(2000, 1, 1),
        role = "USER"
    )

    db_session.add(user)
    assert len(user.provider) >= 50

    with pytest.raises(DataError):
        db_session.flush()


def test_deafult_created_at(db_session, create_user):
    created_at_passed = create_user

    assert created_at_passed is not None
    assert created_at_passed.created_at == datetime(2000, 1, 1)

    init_time = datetime.utcnow()
    deafult = models.User(              # Nothing passed to created_at
        auth_id = "2468101214",
        provider = "google",
        email = "testemail@gmail.com",
        name = "Test Username",
        picture = None,
        role = "USER"
    )

    db_session.add(deafult)
    db_session.flush()

    assert deafult is not None
    assert isinstance(deafult.created_at, datetime)
    assert init_time <= deafult.created_at <= datetime.utcnow()


def test_uniq_user_auth_provider_pair(db_session, create_user):
    user = create_user
    assert user is not None
    assert user.auth_id == "1234567890"
    assert user.provider == "google"

    duplicate_user = models.User(
        auth_id = "1234567890",
        provider = "google",
        email = "test02email@gmail.com",
        name = "Test Username 2",
        picture = None,
        created_at = datetime(2000, 1, 1),
        role = "USER"
    )
    
    db_session.add(duplicate_user)

    with pytest.raises(IntegrityError):
        db_session.flush()