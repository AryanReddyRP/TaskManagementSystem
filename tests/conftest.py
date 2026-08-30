import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from fastapi.testclient import TestClient

from main import app
from src.utils.db import Base, get_db
from src.utils.settings import settings


# --------------------------------------------------
# Test Database
# --------------------------------------------------

TEST_DATABASE_URL = settings.TEST_DB_CONNECTION

test_engine = create_engine(TEST_DATABASE_URL)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False
)


# --------------------------------------------------
# Create Test Tables
# --------------------------------------------------

Base.metadata.create_all(bind=test_engine)


# --------------------------------------------------
# Clean Database Before Every Test
# --------------------------------------------------

@pytest.fixture(autouse=True)
def clean_database():

    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    yield


# --------------------------------------------------
# Override FastAPI Database Dependency
# --------------------------------------------------

def override_get_db():

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


# --------------------------------------------------
# Test Client
# --------------------------------------------------

@pytest.fixture
def client():

    with TestClient(app) as client:
        yield client


# --------------------------------------------------
# Database Fixture
# --------------------------------------------------

@pytest.fixture
def db():

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()


# --------------------------------------------------
# Test User Fixture
# --------------------------------------------------

@pytest.fixture
def test_user(db):

    from src.user.models import UserModel
    from src.user.controller import get_password_hash

    user = UserModel(
        name="Test User",
        username="testuser",
        hash_password=get_password_hash("testpassword"),
        email="test@example.com"
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user