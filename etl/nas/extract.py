"""
NAS extraction layer.

Extracts selected NAS indicators and frequencies from
the e-Sankhyiki source connector.
"""

from __future__ import annotations

import logging

import pandas as pd

from sources.esankhyiki.nas import (
    NAS_BASE_YEAR,
    NAS_INDICATORS,
    NAS_SERIES,
    fetch_nas_data,
)


logger = logging.getLogger(__name__)


# ---------------------------------------------------------
# NAS frequency configuration
# ---------------------------------------------------------

NAS_FREQUENCIES = [
    1,  # Annual
    2,  # Quarterly
]


# ---------------------------------------------------------
# Extract one NAS indicator
# ---------------------------------------------------------

def extract_nas_indicator(
    indicator_code: int,
    frequency_code: int,
    base_year: str = NAS_BASE_YEAR,
    series: str = NAS_SERIES,
) -> pd.DataFrame:
    """
    Extract all available NAS records for one indicator
    and one frequency.

    Parameters
    ----------
    indicator_code : int
        NAS indicator code.

    frequency_code : int
        NAS frequency code.

    base_year : str
        NAS base year.

    series : str
        NAS series.

    Returns
    -------
    pandas.DataFrame
        Extracted NAS data.
    """

    if not isinstance(indicator_code, int):
        raise TypeError(
            "indicator_code must be an integer."
        )

    if not isinstance(frequency_code, int):
        raise TypeError(
            "frequency_code must be an integer."
        )

    logger.info(
        "Starting NAS extraction for indicator %d.",
        indicator_code,
    )

    pages: list[pd.DataFrame] = []

    page = 1

    while True:

        logger.info(
            "Fetching NAS data for indicator %d, page %d.",
            indicator_code,
            page,
        )

        df = fetch_nas_data(
            indicator_code=indicator_code,
            base_year=base_year,
            series=series,
            frequency_code=frequency_code,
            page=page,
            limit=100,
        )

        # -------------------------------------------------
        # No more records
        # -------------------------------------------------

        if df.empty:

            logger.info(
                "No more NAS records for indicator %d, "
                "frequency %d, page %d.",
                indicator_code,
                frequency_code,
                page,
            )

            break

        df["indicator_code"] = indicator_code

        if "frequency_code" not in df.columns:
            df["frequency_code"] = frequency_code

        pages.append(df)

        logger.info(
            "NAS indicator %d, frequency %d, "
            "page %d: %d records.",
            indicator_code,
            frequency_code,
            page,
            len(df),
        )

        page += 1

    # -----------------------------------------------------
    # No records
    # -----------------------------------------------------

    if not pages:

        logger.warning(
            "No NAS data for indicator %d "
            "frequency %d.",
            indicator_code,
            frequency_code,
        )

        return pd.DataFrame()

    # -----------------------------------------------------
    # Combine pages
    # -----------------------------------------------------

    result = pd.concat(
        pages,
        ignore_index=True,
    )

    logger.info(
        "NAS indicator %d data extracted: %d records.",
        indicator_code,
        len(result),
    )

    return result


# ---------------------------------------------------------
# Extract all NAS indicators
# ---------------------------------------------------------

def extract_nas_data(
    indicators: list[int] | None = None,
    frequencies: list[int] | None = None,
    base_year: str = NAS_BASE_YEAR,
    series: str = NAS_SERIES,
) -> pd.DataFrame:
    """
    Extract all selected NAS indicators and frequencies.

    Parameters
    ----------
    indicators : list[int], optional
        NAS indicator codes.

        Defaults to NAS_INDICATORS.

    frequencies : list[int], optional
        NAS frequency codes.

        Defaults to annual and quarterly.

    base_year : str
        NAS base year.

    series : str
        NAS series.

    Returns
    -------
    pandas.DataFrame
        Combined NAS data.
    """

    if indicators is None:
        indicators = NAS_INDICATORS

    if frequencies is None:
        frequencies = NAS_FREQUENCIES

    all_data: list[pd.DataFrame] = []

    # -----------------------------------------------------
    # Indicator loop
    # -----------------------------------------------------

    for indicator_code in indicators:

        if not isinstance(indicator_code, int):
            raise TypeError(
                "NAS indicator codes must be integers."
            )

        logger.info(
            "Processing NAS indicator %d.",
            indicator_code,
        )

        # -------------------------------------------------
        # Frequency loop
        # -------------------------------------------------

        for frequency_code in frequencies:

            if not isinstance(frequency_code, int):
                raise TypeError(
                    "NAS frequency codes must be integers."
                )

            logger.info(
                "Processing NAS indicator %d "
                "with frequency code %d.",
                indicator_code,
                frequency_code,
            )

            df = extract_nas_indicator(
                indicator_code=indicator_code,
                frequency_code=frequency_code,
                base_year=base_year,
                series=series,
            )

            if df.empty:

                logger.warning(
                    "No NAS data for indicator %d "
                    "frequency %d. Skipping this frequency.",
                    indicator_code,
                    frequency_code,
                )

                continue

            # -------------------------------------------------
            # Preserve frequency code if the API response
            # does not provide it as a column.
            # -------------------------------------------------

            if "frequency_code" not in df.columns:

                df["frequency_code"] = frequency_code

            all_data.append(df)

    # -----------------------------------------------------
    # No data
    # -----------------------------------------------------

    if not all_data:

        logger.warning(
            "No NAS data extracted."
        )

        return pd.DataFrame()

    # -----------------------------------------------------
    # Combine indicators and frequencies
    # -----------------------------------------------------

    result = pd.concat(
        all_data,
        ignore_index=True,
    )

    logger.info(
        "NAS extraction completed successfully: "
        "%d total records.",
        len(result),
    )

    logger.info(
        "NAS columns: %s",
        result.columns.tolist(),
    )

    return result