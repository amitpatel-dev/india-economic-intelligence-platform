"""
CPI data extraction from MoSPI e-Sankhyiki.

CPI item-level observations are retrieved by requesting
each division and paginating through the response.

Hierarchy:

    Division
        ↓
    Group
        ↓
    Class
        ↓
    Sub-class
        ↓
    Item
"""

from __future__ import annotations

import logging
from datetime import datetime

import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

import esankhyiki
import pandas as pd


logger = logging.getLogger(__name__)


# =========================================================
# CPI Configuration
# =========================================================

CPI_DATASET = "CPI"

CPI_BASE_YEAR = 2024

CPI_SERIES = "Current"

CPI_PAGE_LIMIT = 100

# CPI metadata contains 13 divisions.
# Verified division codes: 1–13.
CPI_DIVISION_CODES = range(1, 14)


# =========================================================
# Fetch one CPI page
# =========================================================

def fetch_cpi_page(
    *,
    year: int,
    month_code: int,
    division_code: int,
    base_year: int = CPI_BASE_YEAR,
    series: str = CPI_SERIES,
    limit: int = CPI_PAGE_LIMIT,
    page: int = 1,
) -> pd.DataFrame:
    """
    Fetch one page of CPI data for a division.

    Parameters
    ----------
    year : int
        CPI observation year.

    month_code : int
        CPI month code (1-12).

    division_code : int
        CPI division code.

    base_year : int
        CPI base year.

    series : str
        CPI series, e.g. Current or Back.

    limit : int
        Number of records requested per page.

    page : int
        Page number.

    Returns
    -------
    pandas.DataFrame
        CPI records returned by the API.
    """

    filters = {
        "base_year": base_year,
        "series": series,
        "year": year,
        "month_code": month_code,
        "division_code": division_code,
        "limit": limit,
        "page": page,
    }

    logger.debug(
        "Fetching CPI page: "
        "year=%d, month=%d, division=%d, page=%d",
        year,
        month_code,
        division_code,
        page,
    )

    return esankhyiki.get_data(
        CPI_DATASET,
        filters=filters,
        format="dataframe",
    )


# =========================================================
# Fetch all pages for one division
# =========================================================

def fetch_cpi_division(
    *,
    year: int,
    month_code: int,
    division_code: int,
    base_year: int = CPI_BASE_YEAR,
    series: str = CPI_SERIES,
    limit: int = CPI_PAGE_LIMIT,
) -> pd.DataFrame:
    """
    Fetch all pages for one CPI division.

    eSankhyiki raises NoDataError when a page contains
    no more records. This is treated as the normal
    end-of-pagination condition.
    """

    pages: list[pd.DataFrame] = []

    page = 1

    while True:

        try:

            df = fetch_cpi_page(
                year=year,
                month_code=month_code,
                division_code=division_code,
                base_year=base_year,
                series=series,
                limit=limit,
                page=page,
            )

        except esankhyiki.exceptions.NoDataError:

            logger.debug(
                "No more CPI records: "
                "year=%d, month=%d, division=%d, page=%d",
                year,
                month_code,
                division_code,
                page,
            )

            break

        except Exception:

            logger.exception(
                "Failed to fetch CPI data: "
                "year=%d, month=%d, division=%d, page=%d",
                year,
                month_code,
                division_code,
                page,
            )

            raise

        if df.empty:
            break

        pages.append(df)

        logger.debug(
            "CPI page extracted: "
            "year=%d, month=%d, division=%d, "
            "page=%d, records=%d",
            year,
            month_code,
            division_code,
            page,
            len(df),
        )

        page += 1

    if not pages:
        return pd.DataFrame()

    return pd.concat(
        pages,
        ignore_index=True,
    )


# =========================================================
# Fetch complete CPI dataset
# =========================================================

def fetch_cpi_data(
    start_year: int = 2025,
    end_year: int | None = None,
    base_year: int = CPI_BASE_YEAR,
    series: str = CPI_SERIES,
) -> pd.DataFrame:
    """
    Fetch monthly CPI data at item level.

    Extraction hierarchy:

        Year
          ↓
        Month
          ↓
        Division
          ↓
        Pagination
          ↓
        Item-level observations

    Parameters
    ----------
    start_year : int
        Starting observation year.

    end_year : int, optional
        Ending observation year.

        If None, the current year is used.

    base_year : int
        CPI base year.

    series : str
        CPI series.

    Returns
    -------
    pandas.DataFrame
        Extracted CPI data.
    """

    current_date = datetime.now()

    current_year = current_date.year
    current_month = current_date.month

    if end_year is None:
        end_year = current_year

    if start_year > end_year:
        raise ValueError(
            "start_year cannot be greater than end_year."
        )

    logger.info(
        "Starting CPI extraction: "
        "years=%d-%d, base_year=%d, series=%s",
        start_year,
        end_year,
        base_year,
        series,
    )

    all_data: list[pd.DataFrame] = []

    total_divisions = len(
        CPI_DIVISION_CODES
    )

    # -----------------------------------------------------
    # Year loop
    # -----------------------------------------------------

    for year in range(
        start_year,
        end_year + 1,
    ):

        # Do not request future months for current year.
        if year == current_year:
            max_month = current_month
        else:
            max_month = 12

        logger.info(
            "Processing CPI year %d (%d months).",
            year,
            max_month,
        )

        # -------------------------------------------------
        # Month loop
        # -------------------------------------------------

        for month_code in range(
            1,
            max_month + 1,
        ):

            logger.info(
                "Processing CPI %d month %d.",
                year,
                month_code,
            )

            month_data: list[pd.DataFrame] = []

            # ---------------------------------------------
            # Division loop
            # ---------------------------------------------

            for position, division_code in enumerate(
                CPI_DIVISION_CODES,
                start=1,
            ):

                logger.info(
                    "Processing CPI division %d/%d: %d",
                    position,
                    total_divisions,
                    division_code,
                )

                df = fetch_cpi_division(
                    year=year,
                    month_code=month_code,
                    division_code=division_code,
                    base_year=base_year,
                    series=series,
                    limit=CPI_PAGE_LIMIT,
                )

                if df.empty:

                    logger.warning(
                        "No CPI data for "
                        "year=%d, month=%d, division=%d.",
                        year,
                        month_code,
                        division_code,
                    )

                    continue

                month_data.append(df)

                logger.info(
                    "CPI division %d extracted: %d records.",
                    division_code,
                    len(df),
                )

            # ---------------------------------------------
            # Combine current month
            # ---------------------------------------------

            if not month_data:

                logger.warning(
                    "No CPI data found for "
                    "year=%d, month=%d.",
                    year,
                    month_code,
                )

                continue

            month_df = pd.concat(
                month_data,
                ignore_index=True,
            )

            logger.info(
                "CPI %d month %d extracted: %d records.",
                year,
                month_code,
                len(month_df),
            )

            all_data.append(month_df)

    # -----------------------------------------------------
    # No data
    # -----------------------------------------------------

    if not all_data:

        logger.warning(
            "No CPI data extracted."
        )

        return pd.DataFrame()

    # -----------------------------------------------------
    # Combine complete extraction
    # -----------------------------------------------------

    result = pd.concat(
        all_data,
        ignore_index=True,
    )

    logger.info(
        "CPI extraction completed: %d records.",
        len(result),
    )

    logger.info(
        "CPI columns: %s",
        result.columns.tolist(),
    )

    return result


