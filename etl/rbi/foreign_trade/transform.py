"""
Transform RBI  Foreign Trade data Import and Export.
"""

from __future__ import annotations

import logging

import pandas as pd

logger = logging.getLogger(__name__)


def transform_rbi_foreign_trade_data(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Clean and prepare RBI Foreign trade data.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw RBI Foreign Trade data.

    Returns
    -------
    pandas.DataFrame
        Cleaned RBI Foreign Trade data.
    """

    if df.empty:
        logger.warning(
            "Empty RBI Foreign Trade dataframe received."
        )
        return df

    df = df.copy()

    # -------------------------
    # Standardize column names
    # -------------------------

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    # -------------------------
    # Validate schema
    # -------------------------

    required_columns = {
        "indicator",
        "year",
        "month",
        "trade",
        "value",
        "unit",
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    # -------------------------
    # Trim string columns
    # -------------------------

    string_columns = [
        "indicator",
        "year",
        "month",
        "trade",
        "unit",
    ]

    for column in string_columns:

        df[column] = (
            df[column]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    # -------------------------
    # Numeric conversion
    # -------------------------

    df["value"] = pd.to_numeric(
        df["value"],
        errors="coerce",
    )

    if df["value"].isna().any():

        raise ValueError(
            "Invalid numeric values found in 'value'."
        )

    # -------------------------
    # Currency type
    # -------------------------

    currency_map = {
        "₹ Crores": "INR",
        "US $ Millions": "USD",
    }

    df["currency_type"] = (
        df["unit"]
        .map(currency_map)
        .fillna("UNKNOWN")
    )

    # -------------------------
    # Missing values summary
    # -------------------------

    logger.info(
        "Missing values:\n%s",
        df.isna().sum(),
    )

    # -------------------------
    # Duplicate report
    # -------------------------

    duplicate_count = df.duplicated(
        subset=[
            "indicator",
            "year",
            "month",
            "trade",
        ]
    ).sum()

    logger.info(
        "Business key duplicates: %d",
        duplicate_count,
    )

    # -------------------------
    # Sort
    # -------------------------

    df = df.sort_values(
        [
            "year",
            "month",
            "trade",
        ]
    ).reset_index(drop=True)

    logger.info(
        "RBI Foreign Trade transformation completed. (%d rows)",
        len(df),
    )

    return df