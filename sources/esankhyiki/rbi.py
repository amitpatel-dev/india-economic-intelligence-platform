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

def fetch_rbi_data(
        indicator_code:int,
        year: str | None = None,
        sub_indicator_code: int | None = None,
        limit: int = 10
) -> pd.DataFrame:
    """
       Fetch raw Reserve Bank of India (RBI) external sector data from the eSankhyiki API.

       Parameters
       ----------
       indicator_code: int
             indicator_code : int
             RBI indicator code obtained from the eSankhyiki metadata.

       year : str, optional
            Financial year (e.g. "2024-25").

       sub_indicator_code: int, optional
            sub_indicator_code : int, optional
            Sub-indicator code for indicators that contain multiple datasets.

       limit : int, default=10
           Maximum number of records fetched per API page.

       Returns
       -------
       pandas.DataFrame
           Raw RBI data.
       """

    # -------------------------
    # Validate input parameters
    # -------------------------

    if indicator_code <= 0:
        raise ValueError(
            "indicator_code must be greater than 0."
        )

    if limit <= 0:
        raise ValueError(
            "limit must be greater than 0."
        )

    # -------------------------
    # Build request filters
    # -------------------------

    request_filters: dict[str, int | str] = {
        "indicator_code": indicator_code,
        "limit": limit,
    }

    if year is not None:
        request_filters["year"] = year

    if sub_indicator_code is not None:
        request_filters["sub_indicator_code"] = sub_indicator_code


    logger.info(
        "Fetching RBI data with filters: %s",
        request_filters
    )

    # -------------------------
    # Fetch paginated data
    # -------------------------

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

             if df.empty:
                 break

         except NoDataError:
             break

         except Exception as e:
             logger.exception(
                 "Failed to fetch RBI data."
             )
             raise RuntimeError(
                 "Failed to fetch RBI data."
             ) from e

         all_pages.append(df)

         logger.debug(
             "Fetched page %d (%d rows)",
             page,
             len(df),
         )

         if len(df) < limit:
             break

         page += 1

    # -------------------------
    # Combine all pages
    # -------------------------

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




def get_rbi_metadata(
    indicator_code: int,
    sub_indicator_code: int | None = None,
) -> list[dict]:

    return esankhyiki.get_metadata(
        dataset="RBI",
        indicator_code=indicator_code,
        sub_indicator_code=sub_indicator_code,
        format="dict",
    )


def get_latest_rbi_year(
    indicator_code: int,
    sub_indicator_code: int | None = None,
) -> str:
    """
        Determine the latest available yearly RBI period.
    """

    logger.info("Determining latest available RBI period...")

    metadata = get_rbi_metadata(
        indicator_code,
        sub_indicator_code,
    )

    if not metadata:
        raise RuntimeError(
            "No RBI metadata returned."
        )

    years = metadata[0]["dimensions"]["year"]

    if not years:
        raise RuntimeError(
            "No year values found in RBI metadata."
        )

    latest_year = years[0]["id"]

    logger.info(
        "Latest RBI year: %s",
        latest_year,
    )

    return latest_year
