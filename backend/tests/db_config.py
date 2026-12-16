from dotenv import load_dotenv
from pathlib import Path
import os

backend_path = Path(__file__).resolve().parents[1]
env_path = backend_path / ".env"

load_dotenv(env_path)

LOCAL_DATABASE_TEST_USER = os.getenv("LOCAL_DATABASE_TEST_USER")
LOCAL_DATABASE_TEST_PASSWORD = os.getenv("LOCAL_DATABASE_TEST_PASSWORD")

TEST_LOCAL_DATABASE = f"postgresql+psycopg2://{LOCAL_DATABASE_TEST_USER}:{LOCAL_DATABASE_TEST_PASSWORD}@localhost:5432/yt_karaoke_app_test_db"