import requests

GITHUB_API_URL = 'https://api.github.com/users'


def fetch_users(per_page=10):
    """
    Fetches users from the public GitHub API.
    """
    response = requests.get(
        GITHUB_API_URL, params={'per_page': per_page}, timeout=5
    )

    response.raise_for_status()
    return response.json()
