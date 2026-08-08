"""
Generic extractor for RBI datasets.
"""

from __future__ import annotations

import logging

import pandas as pd

from sources.esankhyiki.rbi import (
    fetch_rbi_data,
    get_latest_rbi_year,
    get_rbi_years,
)

logger = logging.getLogger(__name__)


def extract_rbi_data(
    indicator_code: int,
    sub_indicator_code: int,
    year: str | None = None,
    historical: bool = False,
) -> pd.DataFrame:
    """
    Extract RBI dataset.

    Parameters
    ----------
    indicator_code : int
        RBI indicator code.

    sub_indicator_code : int
        RBI sub-indicator code.

    year : str, optional
        Financial year to fetch.

    historical : bool, default=False
        If True, fetch all available years.

    Returns
    -------
    pandas.DataFrame
        Raw RBI data.
    """

    if historical:

        years = get_rbi_years(
            indicator_code=indicator_code,
            sub_indicator_code=sub_indicator_code,
        )

    else:

        if year is None:

            year = get_latest_rbi_year(
                indicator_code=indicator_code,
                sub_indicator_code=sub_indicator_code,
            )

        years = [year]

    logger.info(
        "Extracting RBI data for %d year(s).",
        len(years),
    )

    all_data: list[pd.DataFrame] = []

    for year in years:

        logger.info(
            "Fetching RBI data for %s",
            year,
        )

        df = fetch_rbi_data(
            indicator_code=indicator_code,
            sub_indicator_code=sub_indicator_code,
            year=year,
        )

        if not df.empty:
            all_data.append(df)

    if not all_data:

        logger.warning(
            "No RBI data returned."
        )

        return pd.DataFrame()

    df = pd.concat(
        all_data,
        ignore_index=True,
    )

    logger.info(
        "Successfully extracted %d records.",
        len(df),
    )

    return df

# df = extract_rbi_data(
#     indicator_code=1,
#     sub_indicator_code=12,
#     historical=False,
# )
#
# print(df.columns.tolist())
# print(df.dtypes)
# print(df.head())
# print(df.shape)

df = extract_rbi_data(
    indicator_code=1,
    sub_indicator_code=13,
)

print(df.columns.tolist())
print(df.dtypes)
print(df.head())
print(df.shape)
