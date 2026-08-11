"""
Transform RBI Key Components of India's Balance of Payments data.
"""

from __future__ import annotations

import hashlib
import logging

import pandas as pd

logger = logging.getLogger(__name__)


def create_record_key(
    row: pd.Series,
    key_fields: list[str],
) -> str:
    """
    Create a deterministic SHA-256 record key.
    """

    raw = "|".join(
        str(row[field])
        for field in key_fields
    )

    return hashlib.sha256(
        raw.encode("utf-8")
    ).hexdigest()


def transform_rbi_bop_components_data(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Clean and prepare RBI Key Components of
    India's Balance of Payments data.

    Supports:
        (1,7) Key Components of India's Balance
              of Payments - Rupees
        (1,8) Key Components of India's Balance
              of Payments - US Dollars

    Historical data is retained from the RBI source.
    """

    if df.empty:
        logger.warning(
            "Empty RBI BOP Components dataframe received."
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
        "components",
        "sub_components",
        "value",
        "unit",
    ]

    missing = (
        set(required_columns)
        - set(df.columns)
    )

    if missing:
        raise ValueError(
            f"Missing BOP Components columns: {missing}"
        )

    # -------------------------
    # Clean string columns
    # -------------------------

    string_fields = [
        "indicator",
        "year",
        "components",
        "sub_components",
        "unit",
    ]

    for field in string_fields:

        df[field] = (
            df[field]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    # -------------------------
    # Numeric conversion
    # -------------------------

    # RBI may use "-" for unavailable values.
    df["value"] = (
        df["value"]
        .replace("-", pd.NA)
    )

    df["value"] = pd.to_numeric(
        df["value"],
        errors="coerce",
    )

    # Keep missing source values as None
    # so MySQL stores them as NULL.
    df["value"] = df["value"].astype(object)

    df["value"] = df["value"].where(
        df["value"].notna(),
        None,
    )

    missing_value_count = (
        df["value"].isna().sum()
    )

    logger.info(
        "BOP Components records with missing values: %d",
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

    invalid_currency = ~df[
        "currency_type"
    ].isin(["USD", "INR"])

    if invalid_currency.any():

        logger.error(
            "Unable to determine currency type "
            "for the following indicators:\n%s",
            df.loc[
                invalid_currency,
                "indicator",
            ].unique(),
        )

        raise ValueError(
            "Invalid currency_type detected "
            "in BOP Components data."
        )

    # -------------------------
    # Duplicate report
    # -------------------------

    business_key_fields = [
        "indicator",
        "year",
        "components",
        "sub_components",
    ]

    duplicate_count = df.duplicated(
        subset=business_key_fields
    ).sum()

    logger.info(
        "BOP Components business-key duplicates: %d",
        duplicate_count,
    )

    # -------------------------
    # Generate record key
    # -------------------------

    record_key_fields = [
        "indicator",
        "year",
        "components",
        "sub_components",
        "value",
        "unit",
        "currency_type",
    ]

    df["record_key"] = df.apply(
        create_record_key,
        axis=1,
        key_fields=record_key_fields,
    )

    # -------------------------
    # Validate record key
    # -------------------------

    if df["record_key"].isna().any():

        raise ValueError(
            "NULL values found in BOP Components record_key."
        )

    duplicate_record_keys = (
        df["record_key"].duplicated().sum()
    )

    logger.info(
        "Duplicate BOP Components record keys: %d",
        duplicate_record_keys,
    )

    # -------------------------
    # Missing values summary
    # -------------------------

    logger.info(
        "BOP Components missing values:\n%s",
        df.isna().sum(),
    )

    # -------------------------
    # Sort data
    # -------------------------

    df = df.sort_values(
        by=[
            "year",
            "components",
            "sub_components",
            "currency_type",
        ]
    ).reset_index(drop=True)

    logger.info(
        "RBI BOP Components transformation "
        "completed. (%d rows)",
        len(df),
    )

    return df