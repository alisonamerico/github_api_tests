import pytest
from services.github_service import fetch_users


@pytest.mark.parametrize('qty', [1, 3, 5])
def test_fetch_users_parametrize(qty, mocker):
    """
    Same test with multiple values.
    Using mocked requests to avoid rate limiting.
    """
    # Arrange - mock the response to avoid rate limiting
    fake_users = [{'login': f'user{i}'} for i in range(qty)]

    mocker.patch(
        'services.github_service.requests.get',
        return_value=mocker.Mock(
            json=lambda: fake_users, raise_for_status=lambda: None
        ),
    )

    # Act
    users = fetch_users(qty)

    # Assert
    assert len(users) <= qty
    assert len(users) == qty  # Should match exactly with our mock
