# Python imports
from collections.abc import Generator
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from typing import Any
import pytest

# App Files
from app.db import get_db
from app.main import app
from app.models.models import BaseModel
from tests.db_config import TEST_LOCAL_DATABASE

# Testing Database Engine
test_engine = create_engine(TEST_LOCAL_DATABASE)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    expire_on_commit=False,
)


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    """## Function
    Creates BaseModel before transaction testing, then destroys after."""
    
    BaseModel.metadata.create_all(bind=test_engine)

    yield

    BaseModel.metadata.drop_all(bind=test_engine)


@pytest.fixture
def db_session() -> Generator[Session, Any, None]:
    """## Function
    Creates session for database operation.
    
    ### Session Setup:
    1. Creates connection on the engine.
    2. Creates root transaction.
    3. Binds the connection to the Session object then creates a savepoint.
    
    ### After session operation:
    1. Session closes.
    2. Transactions tests are rolledback.
    3. Connection closes."""

    connection = test_engine.connect()
    transaction = connection.begin()

    session = TestingSessionLocal(
        bind=connection,
        join_transaction_mode="create_savepoint",
    )

    try:
        yield session
    finally:
        session.close()
        transaction.rollback()
        connection.close()


@pytest.fixture
def client(db_session: Generator[Session, Any, None]) -> Generator[TestClient, Any, None]:
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()