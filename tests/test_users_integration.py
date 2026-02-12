import pytest
from services.github_service import fetch_users


@pytest.mark.integration
@pytest.mark.skip(reason='GitHub API rate limit exceeded - skip for now')
def test_fetch_users_integration():
    """
    Calls REAL GitHub API
    """
    # Act
    users = fetch_users(3)

    # Assert
    assert isinstance(users, list)
    assert len(users) > 0
    assert 'login' in users[0]
