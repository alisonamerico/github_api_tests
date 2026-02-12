import pytest
import requests
from services.github_service import fetch_users


def test_timeout_error(mocker):
    """
    Tests how the service handles timeouts.
    """
    # Arrange
    mocker.patch(
        'services.github_service.requests.get',
        side_effect=requests.Timeout('Request timed out'),
    )

    # Act & Assert
    with pytest.raises(requests.Timeout):
        fetch_users()


def test_http_error_handling(mocker):
    """
    Tests HTTP error handling.
    """
    # Arrange
    mocker.patch(
        'services.github_service.requests.get',
        side_effect=requests.HTTPError('404 Not Found'),
    )

    # Act & Assert
    with pytest.raises(requests.HTTPError):
        fetch_users()
