"""
CPI extraction layer.

Calls the CPI source connector and performs
basic extraction-level validation.
"""

from __future__ import annotations

import logging

import pandas as pd

from sources.esankhyiki.cpi import fetch_cpi_data


logger = logging.getLogger(__name__)


def extract_cpi_data(
    start_year: int = 2025,
    end_year: int | None = None,
    base_year: int = 2024,
    series: str = "Current",
) -> pd.DataFrame:
    """
    Extract CPI data from the MoSPI e-Sankhyiki source.

    Parameters
    ----------
    start_year : int
        Starting CPI year.

    end_year : int, optional
        Ending CPI year.

    base_year : int
        CPI base year.

    series : str
        CPI series.

    Returns
    -------
    pandas.DataFrame
        Raw CPI data returned by the source connector.
    """

    logger.info(
        "Starting CPI extraction: "
        "years=%d-%s, base_year=%d, series=%s",
        start_year,
        end_year if end_year is not None else "current",
        base_year,
        series,
    )

    df = fetch_cpi_data(
        start_year=start_year,
        end_year=end_year,
        base_year=base_year,
        series=series,
    )

    if df.empty:
        logger.warning(
            "CPI extraction returned no data."
        )
        return df

    logger.info(
        "CPI extraction completed successfully: "
        "%d rows, %d columns.",
        len(df),
        len(df.columns),
    )

    logger.info(
        "CPI columns: %s",
        df.columns.tolist(),
    )

    return df