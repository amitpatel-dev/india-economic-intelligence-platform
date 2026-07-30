import config.config as config


def get_auth():
    """
    Returns authentication details for Data.gov.in.
    """

    params = {
        "api-key": config.API_KEY
    }

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    return params, headers