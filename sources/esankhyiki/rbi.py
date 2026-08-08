"""
Reusable connector for fetching RBI datasets
from the eSankhyiki API.
"""

from __future__ import annotations

import logging
import urllib3

import esankhyiki
import pandas as pd

from esankhyiki.exceptions import NoDataError

urllib3.disable_warnings(
    urllib3.exceptions.InsecureRequestWarning
)

logger = logging.getLogger(__name__)


def get_rbi_indicators() -> list[dict]:
    """
    Fetch all available RBI indicators.

    Returns
    -------
    list[dict]
        List of available RBI indicators.
    """

    logger.info("Fetching RBI indicators...")

    return esankhyiki.get_indicators("RBI")


def get_rbi_metadata(
    indicator_code: int,
    sub_indicator_code: int,
) -> list[dict]:
    """
    Fetch metadata for an RBI dataset.

    Parameters
    ----------
    indicator_code : int
        RBI indicator code.

    sub_indicator_code : int
        RBI sub-indicator code.

    Returns
    -------
    list[dict]
        RBI metadata.
    """

    return esankhyiki.get_metadata(
        dataset="RBI",
        indicator_code=indicator_code,
        sub_indicator_code=sub_indicator_code,
        format="dict",
    )


def get_rbi_years(
    indicator_code: int,
    sub_indicator_code: int,
) -> list[str]:
    """
    Fetch all available financial years for an RBI dataset.

    Parameters
    ----------
    indicator_code : int

    sub_indicator_code : int

    Returns
    -------
    list[str]
        Available financial years.
    """

    metadata = get_rbi_metadata(
        indicator_code,
        sub_indicator_code,
    )

    if not metadata:
        raise RuntimeError(
            "No RBI metadata returned."
        )

    years = metadata[0]["dimensions"].get("year")

    if not years:
        raise RuntimeError(
            "No year values found."
        )

    return [item["id"] for item in years]


def get_latest_rbi_year(
    indicator_code: int,
    sub_indicator_code: int,
) -> str:
    """
    Fetch latest available financial year.

    Returns
    -------
    str
    """

    return get_rbi_years(
        indicator_code,
        sub_indicator_code,
    )[0]


def fetch_rbi_data(
    indicator_code: int,
    sub_indicator_code: int,
    year: str | None = None,
    limit: int = 100,
) -> pd.DataFrame:
    """
    Fetch raw RBI data.

    Parameters
    ----------
    indicator_code : int
        RBI indicator code.

    sub_indicator_code : int
        RBI sub-indicator code.

    year : str, optional
        Financial year.

    limit : int, default=100
        Page size.

    Returns
    -------
    pandas.DataFrame
        Raw RBI dataset.
    """

    if indicator_code <= 0:
        raise ValueError(
            "indicator_code must be greater than 0."
        )

    if sub_indicator_code <= 0:
        raise ValueError(
            "sub_indicator_code must be greater than 0."
        )

    if limit <= 0:
        raise ValueError(
            "limit must be greater than 0."
        )

    request_filters: dict[str, int|str] = {
        "indicator_code": indicator_code,
        "sub_indicator_code": sub_indicator_code,
        "limit": limit,
    }

    if year is not None:

        if not isinstance(year, str):
            raise TypeError(
                "year must be a financial year string (e.g. '2024-25')."
            )

        request_filters["year"] = year

    logger.info(
        "Fetching RBI data with filters: %s",
        request_filters,
    )

    page = 1
    all_pages: list[pd.DataFrame] = []

    while True:

        request_filters["page"] = page

        try:

            df = esankhyiki.get_data(
                dataset="RBI",
                filters=request_filters,
                format="df",
            )

        except NoDataError:
            break

        except Exception as e:

            logger.exception(
                "Failed to fetch RBI data."
            )

            raise RuntimeError(
                "Failed to fetch RBI data."
            ) from e

        if df.empty:
            break

        all_pages.append(df)

        logger.debug(
            "Fetched page %d (%d rows)",
            page,
            len(df),
        )

        if len(df) < limit:
            break

        page += 1

    if not all_pages:

        logger.warning(
            "No RBI data returned."
        )

        return pd.DataFrame()

    df = pd.concat(
        all_pages,
        ignore_index=True,
    )

    logger.info(
        "Successfully fetched %d RBI records.",
        len(df),
    )

    return df

