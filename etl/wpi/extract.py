from sources.datagov.wpi import fetch_data

from sources.datagov.auth import get_auth


def extract_data(resource_id):
    """
    Extracts records from an API resource.

    Args:
        resource_id (str): Dataset resource ID.

    Returns:
        list[dict]: Records extracted from the API response.
    """

    auth_params, headers = get_auth()

    response = fetch_data(
        resource_id,
        auth_params=auth_params,
        headers=headers,
    )

    data = response.json()

    records = data["records"]

    return records