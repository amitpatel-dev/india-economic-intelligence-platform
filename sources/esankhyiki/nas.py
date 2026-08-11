"""
eSankhyiki NAS connector.

Handles National Accounts Statistics (NAS)
data retrieval from the MoSPI eSankhyiki API.
"""

from __future__ import annotations

import logging
from typing import Any

import pandas as pd
import esankhyiki

import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

logger = logging.getLogger(__name__)

# ---------------------------------------------------------
# NAS configuration
# ---------------------------------------------------------

NAS_BASE_YEAR = "2022-23"
NAS_SERIES = "Current"
NAS_FREQUENCY_CODE = 1

NAS_INDICATORS = [
    1,   # Gross Value Added
    5,   # Gross Domestic Product
    8,   # Gross Capital Formation by Industry of Use
    9,   # Gross Fixed Capital Formation
    10,  # Private Final Consumption Expenditure
    11,  # Government Final Consumption Expenditure
    14,  # Export of Goods and Services
    15,  # Import of Goods and Services
    17,  # Gross National Income
    19,  # Gross National Disposable Income
]

# ---------------------------------------------------------
# Get NAS filters
# ---------------------------------------------------------

def get_nas_filters(
        indicator_code: int,
        base_year: str = NAS_BASE_YEAR,
        series: str = NAS_SERIES,
        frequency_code: int = NAS_FREQUENCY_CODE,
) -> dict[str, Any]:
    """
    Retrieves valid NAS filter values for an indicator.
    """

    if not isinstance(indicator_code, int):
        raise TypeError(
            "Indicator code must be an integer"
        )

    return esankhyiki._client.get_nas_filters(
        series=series,
        frequency_code=frequency_code,
        indicator_code=indicator_code,
        base_year=base_year,
    )

# ---------------------------------------------------------
# Fetch NAS data
# ---------------------------------------------------------

def fetch_nas_data(
        indicator_code: int,
        base_year: str = NAS_BASE_YEAR,
        series: str = NAS_SERIES,
        frequency_code: int = NAS_FREQUENCY_CODE,
        year: str | None = None,
        industry: int | None = None,
        subindustry: int | None = None,
        institutional_sector: int | None = None,
        revision: int | None = None,
        quarter: int | None = None,
        page: int | None = None,
        limit: int | None = None,
) -> pd.DataFrame:
    """
       Fetch NAS data for a specific indicator.

       Parameters
       ----------
       indicator_code : int
           NAS indicator code.

       base_year : str
           NAS base year.

       series : str
           NAS series, normally "Current".

       frequency_code : int
           NAS frequency code.

       year : str, optional
           Financial year such as "2024-25".

       industry : int, optional
           NAS industry code.

       subindustry : int, optional
           NAS sub-industry code.

       institutional_sector : int, optional
           NAS institutional-sector code.

       revision : int, optional
           NAS revision code.

       quarter : str, optional
           Quarter filter.

       page : int, optional
           Page number.

       limit : int, optional
           Number of records per page.

       Returns
       -------
       pandas.DataFrame
           NAS data.
    """

    if not isinstance(indicator_code, int):
        raise TypeError(
            "Indicator code must be an integer"
        )

    params = {
        "base_year": base_year,
        "series": series,
        "frequency_code": frequency_code,
        "indicator_code": indicator_code,
        "year": year,
        "industry": industry,
        "subindustry": subindustry,
        "institutional_sector": institutional_sector,
        "revision": revision,
        "quarter": quarter,
        "page": page,
        "limit": limit,
    }

    # Remove parameters that were not supplied.
    params = {
        key: value
        for key, value in params.items()
        if value is not None
    }

    logger.info(
        "Fetching NAS data for indicator %d",
        indicator_code,
    )

    try:

        response = esankhyiki._client.get_data(
            "NAS",
            params,
        )

    except Exception:

        logger.exception(
            "Failed to fetch NAS data for indicator %d",
            indicator_code,
        )

        raise

    # -----------------------------------------------------
    # Validate response
    # -----------------------------------------------------

    if not isinstance(response, dict):

        raise ValueError(
            "Unexpected NAS API response format."
        )

    if response.get("statuscode") is False:

        raise RuntimeError(
            f"NAS API error for indicator"
            f" {indicator_code}:"
            f" {response.get("error") or response.get("message")}"
        )

    records = response.get(
        "data",
        [],
    )

    if not records:

        logger.warning(
            "No more NAS records for indicator %d, frequency %d.",
            indicator_code,
            frequency_code,
        )

        return pd.DataFrame()

    df = pd.DataFrame(records)

    logger.info(
        "Fetched %d NAS records for indicator %d.",
        len(df),
        indicator_code,
    )
    return df
