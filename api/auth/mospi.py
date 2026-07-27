import requests

import config.config as config
from api import endpoints

_token = None

def login():
    """
        Authenticate with the MOSPI API.

        Returns:
            requests.Response
        """
    url = endpoints.MOSPI_BASE_URL + endpoints.MOSPI_LOGIN

    payload = {
        "email": config.MOSPI_EMAIL,
        "password": config.MOSPI_PASSWORD
    }

    headers = {
        "Content-Type": "application/json"
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers,
        timeout=(10,60),
    )

    response.raise_for_status()
    return response


def get_access_token():
    """
        Returns a valid access token.
        """
    pass


def get_auth():
    """
    Returns authentication details for the HTTP client.
    """
    pass