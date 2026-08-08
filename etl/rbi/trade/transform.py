"""
Transform RBI Trade data.
"""

from __future__ import annotations

import hashlib
import logging

import pandas as pd

logger = logging.getLogger(__name__)


def transform_rbi_trade_data(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Clean and prepare RBI Trade data.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw RBI Trade data.

    Returns
    -------
    pandas.DataFrame
        Cleaned RBI Trade data with record_key.
    """

    if df.empty:
        logger.warning(
            "Empty RBI Trade dataframe received."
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

    required_columns = [
        "indicator",
        "year",
        "country_group",
        "country_sub_group",
        "countries",
        "trade",
        "value",
        "unit",
    ]

    missing = set(required_columns) - set(df.columns)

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
        "country_group",
        "country_sub_group",
        "countries",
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

    df["value"] = df["value"].astype("float64")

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
        .astype(str)
    )

    # -------------------------
    # Duplicate report
    # -------------------------

    duplicate_count = df.duplicated(
        subset=[
            "indicator",
            "year",
            "country_group",
            "country_sub_group",
            "countries",
            "trade",
        ]
    ).sum()

    logger.info(
        "Business key duplicates: %d",
        duplicate_count,
    )

    # -------------------------
    # Generate deterministic
    # record key
    # -------------------------

    record_key_columns = [
        "indicator",
        "year",
        "country_group",
        "country_sub_group",
        "countries",
        "trade",
        "value",
        "unit",
        "currency_type",
    ]

    def create_record_key(row: pd.Series) -> str:

        raw = "|".join(
            str(row[column])
            for column in record_key_columns
        )

        return hashlib.sha256(
            raw.encode("utf-8")
        ).hexdigest()

    df["record_key"] = df.apply(
        create_record_key,
        axis=1,
    )

    # -------------------------
    # Check record key
    # -------------------------

    if df["record_key"].isna().any():

        raise ValueError(
            "NULL values found in record_key."
        )

    duplicate_record_keys = (
        df["record_key"].duplicated().sum()
    )

    logger.info(
        "Duplicate record keys: %d",
        duplicate_record_keys,
    )

    # -------------------------
    # Missing values summary
    # -------------------------

    logger.info(
        "Missing values:\n%s",
        df.isna().sum(),
    )

    # -------------------------
    # Sort data
    # -------------------------

    df = df.sort_values(
        by=[
            "year",
            "country_group",
            "country_sub_group",
            "countries",
            "trade",
        ]
    ).reset_index(drop=True)

    logger.info(
        "RBI Trade transformation completed. (%d rows)",
        len(df),
    )

    return df

