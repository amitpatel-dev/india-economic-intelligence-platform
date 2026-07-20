from api.client import fetch_data


def extract_data(resource_id):
    """
    Extracts records from a Data.gov.in API resource.

    Args:
        resource_id (str): Dataset resource ID.

    Returns:
        list[dict]: Records extracted from the API response.
    """

    response = fetch_data(resource_id)

    data = response.json()

    records = data["records"]

    return records