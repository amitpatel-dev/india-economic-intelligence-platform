"""
    Indicator 1 – Direction of Foreign Trade – Rupees
"""


import logging

import pandas as pd

from sources.esankhyiki.rbi import (
    fetch_rbi_data,
    get_latest_rbi_year,
)

logger = logging.getLogger(__name__)

def extract_rbi_data(
        indicator_code: int,
        sub_indicator_code: int,
        year: str | None = None,
) -> pd.DataFrame:
    """
    Extract RBI data for the latest available financial year.

    Parameters
    ----------
    indicator_code : int
    RBI indicator code obtained from the eSankhyiki metadata.

    sub_indicator_code : int
    RBI sub-indicator code obtained from the metadata.

    year : str, optional
    Financial year. If None, the latest available year is used.

    Returns
    -------
    pandas.DataFrame
        Combined RBI data.
    """

    if year is None:
        year = get_latest_rbi_year(
            indicator_code=indicator_code,
            sub_indicator_code=sub_indicator_code,
        )

    logger.info(
        "Using RBI financial year: %s",
        year,
    )

    df = fetch_rbi_data(
        indicator_code=indicator_code,
        sub_indicator_code=sub_indicator_code,
        year=year,
    )

    if df.empty:
        logger.warning(
            "No RBI data returned."
        )

    return df



