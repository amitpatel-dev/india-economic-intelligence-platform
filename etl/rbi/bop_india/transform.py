"""
Transform RBI India's Overall Balance of Payments data.
"""

from __future__ import annotations

import hashlib
import logging

import pandas as pd

logger = logging.getLogger(__name__)


def transform_rbi_bop_data(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Clean and prepare RBI India's Overall Balance of Payments data.

    Supports:
        (1,5) India's Overall Balance of Payments - US Dollars
        (1,6) India's Overall Balance of Payments - Rupees

    Parameters
    ----------
    df : pandas.DataFrame
        Raw RBI BOP data.

    Returns
    -------
    pandas.DataFrame
        Cleaned RBI BOP data.
    """

    if df.empty:
        logger.warning(
            "Empty RBI BOP dataframe received."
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
        "bop_overall",
        "transaction_type",
        "value",
        "unit",
    ]

    missing = (
        set(required_columns)
        - set(df.columns)
    )

    if missing:
        raise ValueError(
            f"Missing required BOP columns: {missing}"
        )

    # -------------------------
    # Clean string columns
    # -------------------------

    string_columns = [
        "indicator",
        "year",
        "bop_overall",
        "transaction_type",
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

    # RBI uses "-" for unavailable/missing values.
    df["value"] = (
        df["value"]
        .replace("-", pd.NA)
    )

    df["value"] = pd.to_numeric(
        df["value"],
        errors="coerce",
    )

    # Convert pandas missing values to None
    # so MySQL stores them as NULL.
    df["value"] = df["value"].astype(object)
    df["value"] = df["value"].where(
        df["value"].notna(),
        None,
    )
    missing_value_count = df["value"].isna().sum()

    logger.info(
        "BOP records with missing value: %d",
        missing_value_count,
    )

    # -------------------------
    # Currency type
    # -------------------------

    df["currency_type"] = (
        df["indicator"]
        .str.contains(
            "US Dollars",
            case=False,
            na=False,
        )
        .map({
            True: "USD",
            False: "INR",
        })
    )

    # -------------------------
    # Validate currency mapping
    # -------------------------

    invalid_currency = ~df["currency_type"].isin(
        ["USD", "INR"]
    )

    if invalid_currency.any():

        raise ValueError(
            "Unable to determine currency_type "
            "from indicator."
        )

    # -------------------------
    # Duplicate report
    # -------------------------

    business_key_columns = [
        "indicator",
        "year",
        "bop_overall",
        "transaction_type",
    ]

    duplicate_count = df.duplicated(
        subset=business_key_columns
    ).sum()

    logger.info(
        "BOP business-key duplicates: %d",
        duplicate_count,
    )

    # -------------------------
    # Generate record key
    # -------------------------

    def create_record_key(
        row: pd.Series,
        key_fields: list[str]
    ) -> str:

        raw = "|".join(
            str(row[field])
            for field in key_fields
        )

        return hashlib.sha256(
            raw.encode("utf-8")
        ).hexdigest()

    record_key_fields = [
        "indicator",
        "year",
        "bop_overall",
        "transaction_type",
        "value",
        "unit",
        "currency_type",
    ]

    df["record_key"] = df.apply(
        create_record_key,
        axis=1,
        key_fields = record_key_fields,
    )

    # -------------------------
    # Validate record key
    # -------------------------

    if df["record_key"].isna().any():

        raise ValueError(
            "NULL values found in BOP record_key."
        )

    duplicate_record_keys = (
        df["record_key"].duplicated().sum()
    )

    logger.info(
        "Duplicate BOP record keys: %d",
        duplicate_record_keys,
    )

    # -------------------------
    # Missing values summary
    # -------------------------

    logger.info(
        "BOP missing values:\n%s",
        df.isna().sum(),
    )

    # -------------------------
    # Sort data
    # -------------------------

    df = df.sort_values(
        by=[
            "year",
            "bop_overall",
            "transaction_type",
            "currency_type",
        ]
    ).reset_index(drop=True)

    logger.info(
        "RBI BOP transformation completed. (%d rows)",
        len(df),
    )

    return df
