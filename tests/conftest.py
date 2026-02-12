import pytest
from app import app


@pytest.fixture
def client():
    """
    Fixture that creates HTTP test client for Flask.
    """
    with app.test_client() as client:
        yield client


@pytest.fixture
def sample_username():
    return 'octocat'
