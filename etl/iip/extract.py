"""
Extract IIP data from eSankhyiki.
"""

from __future__ import annotations

import logging
import re

import esankhyiki
import pandas as pd
from esankhyiki.exceptions import NoDataError

from sources.esankhyiki.iip import (
    fetch_iip_data,
    get_latest_iip_period,
)

logger = logging.getLogger(__name__)

FIRST_IIP_YEAR = 2023
FIRST_IIP_MONTH = 4


def extract_iip_data(
    start_year: int = FIRST_IIP_YEAR,
) -> pd.DataFrame:
    """
    Extract monthly IIP data from eSankhyiki.

    IIP monthly data is available from April 2023.
    Extraction continues through the latest available
    month reported by eSankhyiki.
    """

    # -------------------------------------------------
    # Validate start year
    # -------------------------------------------------

    if start_year < FIRST_IIP_YEAR:

        logger.warning(
            "Adjusting start_year from %d to %d.",
            start_year,
            FIRST_IIP_YEAR,
        )

        start_year = FIRST_IIP_YEAR

    # -------------------------------------------------
    # Determine latest available period
    # -------------------------------------------------

    latest_year, latest_month = get_latest_iip_period()

    logger.info(
        "Latest available IIP period: %d-%02d",
        latest_year,
        latest_month,
    )

    if start_year > latest_year:

        raise ValueError(
            f"start_year ({start_year}) is greater than "
            f"the latest available year ({latest_year})."
        )

    # -------------------------------------------------
    # Extract monthly data
    # -------------------------------------------------

    all_data: list[pd.DataFrame] = []

    for year in range(
        start_year,
        latest_year + 1,
    ):

        first_month = (
            FIRST_IIP_MONTH
            if year == FIRST_IIP_YEAR
            else 1
        )

        last_month = (
            latest_month
            if year == latest_year
            else 12
        )

        for month in range(
            first_month,
            last_month + 1,
        ):

            try:

                df = fetch_iip_data(
                    frequency="Monthly",
                    year=year,
                    month_code=month,
                )

                if df.empty:

                    logger.warning(
                        "No records returned for %d-%02d.",
                        year,
                        month,
                    )

                    continue

                all_data.append(df)

                logger.info(
                    "Fetched %d-%02d (%d records).",
                    year,
                    month,
                    len(df),
                )

            except NoDataError:

                logger.warning(
                    "No IIP data available for %d-%02d.",
                    year,
                    month,
                )

                continue

    # -------------------------------------------------
    # Combine results
    # -------------------------------------------------

    if not all_data:

        logger.warning(
            "No IIP data extracted."
        )

        return pd.DataFrame()

    result = pd.concat(
        all_data,
        ignore_index=True,
    )

    logger.info(
        "Successfully extracted %d IIP records.",
        len(result),
    )

    return result



def extract_iip_annual_data(
    start_financial_year: str = "2023-24",
) -> pd.DataFrame:
    """
    Extract annual IIP data from eSankhyiki.

    Annual IIP data is available from FY 2023-24
    onwards.
    """

    # -------------------------------------------------
    # Validate start financial year
    # -------------------------------------------------

    if not re.fullmatch(
        r"\d{4}-\d{2}",
        start_financial_year,
    ):
        raise ValueError(
            "start_financial_year must be in YYYY-YY format "
            "(e.g. 2023-24)."
        )

    if start_financial_year < "2023-24":
        raise ValueError(
            "IIP annual data is available "
            "from financial year 2023-24 onwards."
        )

    # -------------------------------------------------
    # Get available annual periods
    # -------------------------------------------------

    metadata = esankhyiki.get_metadata(
        dataset="IIP",
        base_year="2022-23",
        frequency="Annually",
        format="dict",
    )

    annual_years = [
        item["financial_year"]
        for item in metadata.get(
            "financial_year",
            [],
        )
    ]

    if not annual_years:
        raise RuntimeError(
            "No annual IIP financial years were "
            "returned by eSankhyiki metadata."
        )

    # -------------------------------------------------
    # Determine available periods
    # -------------------------------------------------

    annual_years = sorted(
        annual_years,
        key=lambda x: int(x[:4]),
    )

    logger.info(
        "Available annual IIP periods: %s",
        annual_years,
    )

    latest_financial_year = annual_years[-1]

    logger.info(
        "Latest annual IIP period: %s",
        latest_financial_year,
    )

    # -------------------------------------------------
    # Filter requested range
    # -------------------------------------------------

    selected_years = [
        financial_year
        for financial_year in annual_years
        if financial_year >= start_financial_year
    ]

    if not selected_years:
        raise ValueError(
            f"No annual IIP periods available from "
            f"{start_financial_year}."
        )

    # -------------------------------------------------
    # Extract
    # -------------------------------------------------

    all_data: list[pd.DataFrame] = []

    for financial_year in selected_years:

        try:

            df = fetch_iip_data(
                frequency="Annually",
                financial_year=financial_year,
            )

            if df.empty:

                logger.warning(
                    "No annual IIP data for %s.",
                    financial_year,
                )

                continue

            all_data.append(df)

            logger.info(
                "Fetched annual IIP data for %s "
                "(%d records).",
                financial_year,
                len(df),
            )

        except NoDataError:

            logger.warning(
                "No annual IIP data available for %s.",
                financial_year,
            )

            continue

    # -------------------------------------------------
    # Combine
    # -------------------------------------------------

    if not all_data:

        logger.warning(
            "No annual IIP data extracted."
        )

        return pd.DataFrame()

    result = pd.concat(
        all_data,
        ignore_index=True,
    )

    logger.info(
        "Successfully extracted %d annual IIP records.",
        len(result),
    )

    return result