"""Pytest configuration and shared fixtures"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database import Base, get_db


# Create in-memory SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Override the get_db dependency to use test database"""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


@pytest.fixture(scope="session")
def test_app():
    """Create a test application with overridden dependencies"""
    app.dependency_overrides[get_db] = override_get_db
    return app


@pytest.fixture(scope="session")
def client(test_app):
    """Create a test client"""
    return TestClient(test_app)


@pytest.fixture(autouse=True)
def setup_database():
    """Create tables before each test and drop them after"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


# Sample test data fixtures
@pytest.fixture
def sample_user():
    """Sample user data for testing"""
    return {
        "name": "John Doe",
        "email": "john@example.com",
        "role": "developer"
    }


@pytest.fixture
def sample_user_2():
    """Another sample user for testing multiple users"""
    return {
        "name": "Jane Smith",
        "email": "jane@example.com",
        "role": "manager"
    }
