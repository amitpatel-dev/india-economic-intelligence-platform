"""
Handles communication with external APIs.

Responsibilities:
- Send HTTP requests
- Receive API responses
- Validate responses
- Return structured data
"""

import requests
from api import endpoints
import config.config as config


def fetch_data(
    resource_id,
    *,
    response_format="json",
    limit=100,
    offset=0,
):
    """
    Sends an HTTP GET request to a Data.gov.in resource.

    Args:
        resource_id (str): Dataset resource ID.
        response_format (str): Response format.
        limit (int): Number of records to fetch.
        offset (int): Starting record.

    Returns:
        requests.Response: HTTP response returned by the server.
    """

    url = endpoints.BASE_URL + resource_id

    params = {
        "api-key": config.API_KEY,
        "format": response_format,
        "limit": limit,
        "offset": offset,
    }

    response = requests.get(
        url,
        params=params,
        timeout=10,
    )

    response.raise_for_status()

    return response

