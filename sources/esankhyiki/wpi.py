"""
Reusable connector for fetching Wholesale Price Index (WPI)
data from the eSankhyiki API.
"""

from __future__ import annotations

import logging
import urllib3

import esankhyiki
import pandas as pd

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

logger = logging.getLogger(__name__)

def fetch_wpi_data(
    base_year: str = "2011-12",
    year: int | None = None,
    month_code: int | None = None,
    limit: int = 1000,
) -> pd.DataFrame:
    """
    Fetch raw Wholesale Price Index (WPI) data from the eSankhyiki API.

    Parameters
    ----------
    base_year : str, default="2011-12"
        WPI base year.

    year : int, optional
        Calendar year.

    month_code : int, optional
        Month number (1-12).

    limit : int, default=1000
        Maximum number of records fetched per API page.

    Returns
    -------
    pandas.DataFrame
        Raw WPI data.
    """

    # -------------------------
    # Validate input parameters
    # -------------------------

    if year is not None and year < 2012:
        raise ValueError(
            "WPI data is not available before 2012."
        )

    if month_code is not None:

        if year is None:
            raise ValueError(
                "year is required when month_code is specified."
            )

        if not 1 <= month_code <= 12:
            raise ValueError(
                "month_code must be between 1 and 12."
            )

    # -------------------------
    # Build request filters
    # -------------------------

    request_filters = {
        "base_year": base_year,
        "limit": limit,
    }

    if year is not None:
        request_filters["year"] = str(year)

    if month_code is not None:
        request_filters["month_code"] = str(month_code)

    logger.info(
        "Fetching WPI data with filters: %s",
        request_filters,
    )

    # -------------------------
    # Fetch paginated data
    # -------------------------

    page = 1
    all_pages = []

    try:

        while True:

            request_filters["page"] = page

            df: pd.DataFrame = esankhyiki.get_data(
                dataset="WPI",
                filters=request_filters,
                format="df",
            )

            if df.empty:
                break

            all_pages.append(df)

            logger.debug(
                "Fetched page %d (%d records).",
                page,
                len(df),
            )

            if len(df) < limit:
                break

            page += 1

    except Exception as e:

        if "No Data Found" in str(e):
            raise

        logger.exception("Failed to fetch WPI data.")

        raise RuntimeError(
            "Failed to fetch WPI data."
        ) from e

    # -------------------------
    # Combine all pages
    # -------------------------

    if not all_pages:
        logger.warning("No WPI data returned.")
        return pd.DataFrame()

    df = pd.concat(
        all_pages,
        ignore_index=True,
    )

    # -------------------------
    # Validate returned schema
    # -------------------------

    required_columns = {
        "year",
        "month",
        "majorgroup",
        "group",
        "subgroup",
        "sub_subgroup",
        "item",
        "index_value",
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"WPI dataset missing expected columns: {missing}"
        )

    logger.info(
        "Successfully fetched %d WPI records.",
        len(df),
    )

    return df



def get_latest_wpi_period(
        base_year: str = "2011-12",
) -> tuple[int, int]:
    """
    Determine the latest available monthly WPI period.

    Returns
    -------
    tuple[int, int]
        Latest available (year, month_code).
    """

    logger.info("Determining latest available WPI period...")

    metadata = esankhyiki.get_metadata(
        dataset="WPI",
        base_year=base_year,
        format="dict",
    )

    latest_year = max(item["year"] for item in metadata["year"])

    for month in range(12, 0, -1):

        try:

            df = fetch_wpi_data(
                base_year=base_year,
                year=latest_year,
                month_code=month,
            )

            if not df.empty:

                logger.info(
                    "Latest available WPI period: %d-%02d",
                    latest_year,
                    month,
                )

                return latest_year, month

        except Exception as e:

            logger.debug(
                "No data for %d-%02d: %s",
                latest_year,
                month,
                e,
            )

    raise RuntimeError(
        "Unable to determine the latest available WPI period."
    )