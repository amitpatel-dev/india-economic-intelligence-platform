"""
Reusable connector for fetching Index of Industrial Production (IIP)
data from the eSankhyiki API.
"""

from __future__ import annotations

import logging
import re

import esankhyiki
import pandas as pd
from esankhyiki.exceptions import NoDataError

logger = logging.getLogger(__name__)

VALID_FREQUENCIES = ["Monthly", "Annually"]


def fetch_iip_data(
    frequency: str,
    base_year: str = "2022-23",
    year: int | None = None,
    financial_year: str | None = None,
    month_code: int | None = None,
    limit: int = 1000,
    **extra_filters,
) -> pd.DataFrame:
    """
    Fetch raw IIP data from the eSankhyiki API.

    Supports both Monthly and Annually IIP data.
    """

    frequency = frequency.strip().title()

    if frequency not in VALID_FREQUENCIES:
        raise ValueError(
            f"Invalid frequency '{frequency}'. "
            f"Choose from: {VALID_FREQUENCIES}"
        )

    request_filters = {
        "base_year": base_year,
        "limit": limit,
    }

    # -------------------------------------------------
    # Monthly IIP
    # -------------------------------------------------

    if frequency == "Monthly":

        if year is None:
            raise ValueError(
                "year is required for monthly IIP data."
            )

        if year < 2023:
            raise ValueError(
                "IIP monthly data is available "
                "from 2023 onwards."
            )

        if month_code is None:
            raise ValueError(
                "month_code is required for monthly IIP data."
            )

        if not 1 <= month_code <= 12:
            raise ValueError(
                "month_code must be between 1 and 12."
            )

        # financial_year is optional for monthly data.
        if financial_year is not None:
            if not re.fullmatch(
                r"\d{4}-\d{2}",
                financial_year,
            ):
                raise ValueError(
                    "financial_year must be in YYYY-YY format "
                    "(e.g. 2023-24)."
                )

            if financial_year < "2023-24":
                raise ValueError(
                    "IIP data is available "
                    "from financial year 2023-24 onwards."
                )

            extra_filters["financial_year"] = financial_year

        extra_filters["year"] = year
        extra_filters["month_code"] = month_code

        required_columns = {
            "base_year",
            "year",
            "month",
            "type",
            "category",
            "sub_category",
            "index",
            "growth_rate",
        }

    # -------------------------------------------------
    # Annual IIP
    # -------------------------------------------------

    else:

        if financial_year is None:
            raise ValueError(
                "financial_year is required "
                "for annual IIP data."
            )

        if not re.fullmatch(
            r"\d{4}-\d{2}",
            financial_year,
        ):
            raise ValueError(
                "financial_year must be in YYYY-YY format "
                "(e.g. 2023-24)."
            )

        if financial_year < "2023-24":
            raise ValueError(
                "IIP annual data is available "
                "from financial year 2023-24 onwards."
            )

        extra_filters["financial_year"] = financial_year

        required_columns = {
            "base_year",
            "year",
            "type",
            "category",
            "sub_category",
            "index",
            "growth_rate",
        }

    request_filters.update(extra_filters)

    logger.info(
        "Fetching IIP %s data with filters: %s",
        frequency,
        request_filters,
    )

    # -------------------------------------------------
    # API request
    # -------------------------------------------------

    try:

        df = esankhyiki.get_data(
            dataset="IIP",
            filters=request_filters,
            format="df",
        )

        if not isinstance(df, pd.DataFrame):
            raise ValueError(
                "Unexpected IIP API response. "
                "Expected pandas DataFrame."
            )

        missing = required_columns - set(df.columns)

        if missing:
            raise ValueError(
                f"IIP dataset missing expected columns: {missing}"
            )

        logger.info(
            "Successfully fetched %d IIP %s records.",
            len(df),
            frequency.lower(),
        )

        return df

    except NoDataError:

        logger.warning(
            "No IIP %s data found for filters: %s",
            frequency.lower(),
            request_filters,
        )

        raise

    except Exception:

        logger.exception(
            "Failed to fetch IIP %s data.",
            frequency.lower(),
        )

        raise


def get_latest_iip_period(
    base_year: str = "2022-23",
) -> tuple[int, int]:
    """
    Determine the latest available monthly IIP period.

    Returns
    -------
    tuple[int, int]
        Latest available (year, month_code).
    """

    logger.info(
        "Determining latest available IIP period..."
    )

    metadata = esankhyiki.get_metadata(
        dataset="IIP",
        base_year=base_year,
        frequency="Monthly",
        format="dict",
    )

    latest_year = max(
        item["year"]
        for item in metadata["year"]
    )

    logger.info(
        "Latest year reported by metadata: %d",
        latest_year,
    )

    for month in range(12, 0, -1):

        try:

            df = fetch_iip_data(
                frequency="Monthly",
                base_year=base_year,
                year=latest_year,
                month_code=month,
            )

            if not df.empty:

                logger.info(
                    "Latest available IIP period: %d-%02d",
                    latest_year,
                    month,
                )

                return latest_year, month

        except NoDataError:

            logger.debug(
                "No IIP data for %d-%02d",
                latest_year,
                month,
            )

            continue

    raise RuntimeError(
        "Unable to determine the latest available IIP period."
    )

