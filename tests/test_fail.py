import pytest
from services.github_service import fetch_users


@pytest.mark.xfail(reason='Known bug')
def test_known_bug():
    assert False


@pytest.mark.xfail(reason='Known bug when per_page > 100')
def test_expected_failure():
    fetch_users(200)
