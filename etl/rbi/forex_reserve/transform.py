"""
Transform RBI Foreign Exchange Reserve data.
"""

from __future__ import annotations

import hashlib
import logging

import pandas as pd

logger = logging.getLogger(__name__)


def transform_rbi_forex_reserve_data(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Clean and prepare RBI Foreign Exchange Reserve data.

    Supports:
        - Foreign Exchange Reserve Monthly
        - Foreign Exchange Reserve Annual

    Only records from 2000 onward are retained.
    """

    if df.empty:
        logger.warning(
            "Empty RBI Forex Reserve dataframe received."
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
    # Validate basic schema
    # -------------------------

    required_columns = [
        "indicator",
        "year",
        "foreign_exchange_reserve_type",
        "foreign_exchange_reserve_currency",
        "value",
        "unit",
    ]

    missing = (
        set(required_columns)
        - set(df.columns)
    )

    if missing:
        raise ValueError(
            f"Missing Forex Reserve columns: {missing}"
        )

    # -------------------------
    # Add month for annual data
    # -------------------------

    if "month" not in df.columns:
        df["month"] = ""

    # -------------------------
    # Clean string columns
    # -------------------------

    string_columns = [
        "indicator",
        "year",
        "month",
        "foreign_exchange_reserve_type",
        "foreign_exchange_reserve_currency",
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
    # Filter from 2000 onward
    # -------------------------

    df["year_numeric"] = pd.to_numeric(
        df["year"].str[:4],
        errors="coerce",
    )

    invalid_years = df[
        df["year_numeric"].isna()
    ]

    if not invalid_years.empty:

        logger.warning(
            "Unable to parse %d Forex Reserve year values.",
            len(invalid_years),
        )

    df = df[
        df["year_numeric"].ge(2000)
    ].copy()

    df.drop(
        columns=["year_numeric"],
        inplace=True,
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

    df["value"] = df["value"].astype(object)

    df["value"] = df["value"].where(
        df["value"].notna(),
        None,
    )

    missing_value_count = df["value"].isna().sum()

    logger.info(
        "Forex Reserve records with missing values: %d",
        missing_value_count,
    )

    # -------------------------
    # Validate reserve currency
    # -------------------------

    expected_currencies = {
        "Crore",
        "US Dollar",
        "SDR",
    }

    actual_currencies = set(
        df[
            "foreign_exchange_reserve_currency"
        ].unique()
    )

    unexpected_currencies = (
        actual_currencies
        - expected_currencies
        - {""}
    )

    if unexpected_currencies:

        logger.warning(
            "Unexpected Forex Reserve currencies found: %s",
            unexpected_currencies,
        )

    # -------------------------
    # Duplicate report
    # -------------------------

    business_key_fields = [
        "indicator",
        "year",
        "month",
        "foreign_exchange_reserve_type",
        "foreign_exchange_reserve_currency",
    ]

    duplicate_count = df.duplicated(
        subset=business_key_fields
    ).sum()

    logger.info(
        "Forex Reserve business-key duplicates: %d",
        duplicate_count,
    )

    # -------------------------
    # Generate deterministic key
    # -------------------------

    record_key_fields = [
        "indicator",
        "year",
        "month",
        "foreign_exchange_reserve_type",
        "foreign_exchange_reserve_currency",
        "value",
        "unit",
    ]

    def create_record_key(
        row: pd.Series,
        key_fields: list[str],
    ) -> str:

        raw = "|".join(
            str(row[field])
            for field in key_fields
        )

        return hashlib.sha256(
            raw.encode("utf-8")
        ).hexdigest()

    df["record_key"] = df.apply(
        create_record_key,
        axis=1,
        key_fields=record_key_fields,
    )

    # -------------------------
    # Validate record keys
    # -------------------------

    if df["record_key"].isna().any():

        raise ValueError(
            "NULL values found in Forex Reserve record_key."
        )

    duplicate_record_keys = (
        df["record_key"].duplicated().sum()
    )

    logger.info(
        "Duplicate Forex Reserve record keys: %d",
        duplicate_record_keys,
    )

    # -------------------------
    # Missing values summary
    # -------------------------

    logger.info(
        "Forex Reserve missing values:\n%s",
        df.isna().sum(),
    )

    # -------------------------
    # Sort
    # -------------------------

    df = df.sort_values(
        by=[
            "year",
            "month",
            "foreign_exchange_reserve_type",
            "foreign_exchange_reserve_currency",
        ]
    ).reset_index(drop=True)

    logger.info(
        "RBI Forex Reserve transformation completed. (%d rows)",
        len(df),
    )

    return df

