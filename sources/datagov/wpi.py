"""
Handles communication with external APIs.

Responsibilities:
- Send HTTP requests
- Receive API responses
- Validate responses
- Return structured data
"""

import requests
from sources.datagov import endpoints



def fetch_data(
    resource_id,
    *,
    auth_params=None,
    headers=None,
    response_format="json",
    limit=1000,
    offset=0,
):
    """
    Sends an HTTP GET request to an API resource.

    Args:
        resource_id (str): Dataset resource ID.
        response_format (str): Response format.
        limit (int): Number of records to fetch.
        offset (int): Starting record.

    Returns:
        requests.Response: HTTP response returned by the server.
    """

    url = endpoints.BASE_URL + resource_id

    if auth_params is None:
       auth_params = {}

    if headers is None:
        headers = {}

    params = {
        **auth_params,
        "format": response_format,
        "limit": limit,
        "offset": offset,
    }


    response = requests.get(
        url,
        params=params,
        headers=headers,
        timeout=(10,60),
    )


    response.raise_for_status()

    return response