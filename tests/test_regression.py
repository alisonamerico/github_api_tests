import json
from http import HTTPStatus

import pytest


@pytest.mark.regression
def test_users_endpoint_handles_gracefully(client):
    """
    Test that the route handles errors gracefully.
    Even if external API fails, the route should not crash.
    """

    response = client.get('/users')

    # Should return proper JSON response even when GitHub API fails
    assert response.status_code in [
        HTTPStatus.OK,
        HTTPStatus.INTERNAL_SERVER_ERROR,
    ]

    # Response should always be valid JSON

    try:
        data = json.loads(response.data)
        assert isinstance(data, (list, dict))
    except json.JSONDecodeError:
        assert False, 'Response is not valid JSON'
