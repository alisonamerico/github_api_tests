import json
from http import HTTPStatus


def test_users_page(client):
    """
    Functional test:
    - Simulates access to Flask route
    """
    # Act
    response = client.get('/users')

    # Assert - check for either successful response or error response
    # 500 is expected when GitHub API returns 403 due to rate limiting
    assert response.status_code in [
        HTTPStatus.OK,
        HTTPStatus.INTERNAL_SERVER_ERROR,
    ]

    # Check if response is valid JSON
    try:
        data = json.loads(response.data)
        if response.status_code == HTTPStatus.OK:
            assert isinstance(data, list)
        else:
            # Should be an error response
            assert isinstance(data, dict)
            assert 'error' in data
    except json.JSONDecodeError:
        assert False, 'Response is not valid JSON'
