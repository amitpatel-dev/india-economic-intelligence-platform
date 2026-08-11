"""
Transform MoSPI CPI data.

Cleans and prepares CPI item-level observations
for loading into the fact_cpi table.
"""

from __future__ import annotations

import hashlib
import logging

import pandas as pd


logger = logging.getLogger(__name__)


def transform_cpi_data(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Clean and prepare CPI item-level data.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw CPI data returned by the source connector.

    Returns
    -------
    pandas.DataFrame
        Cleaned CPI item-level data.
    """

    if df.empty:
        logger.warning(
            "Empty CPI dataframe received."
        )
        return df

    df = df.copy()

    # -----------------------------------------------------
    # Standardize column names
    # -----------------------------------------------------

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    # -----------------------------------------------------
    # Validate source schema
    # -----------------------------------------------------

    required_columns = {
        "base_year",
        "series",
        "year",
        "month",
        "state",
        "sector",
        "division",
        "group",
        "class",
        "sub_class",
        "item",
        "code",
        "index",
        "inflation",
        "imputation",
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required CPI columns: {missing}"
        )

    # -----------------------------------------------------
    # Keep item-level observations only
    # -----------------------------------------------------

    initial_rows = len(df)

    df = df[
        df["item"].notna()
    ].copy()

    removed_rows = initial_rows - len(df)

    logger.info(
        "Removed %d non-item CPI hierarchy rows.",
        removed_rows,
    )

    if df.empty:
        raise ValueError(
            "No item-level CPI records remain."
        )

    # -----------------------------------------------------
    # Clean string columns
    # -----------------------------------------------------

    string_columns = [
        "base_year",
        "series",
        "year",
        "month",
        "state",
        "sector",
        "division",
        "group",
        "class",
        "sub_class",
        "item",
        "code",
    ]

    for column in string_columns:

        df[column] = (
            df[column]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    # -----------------------------------------------------
    # Year
    # -----------------------------------------------------

    df["year"] = pd.to_numeric(
        df["year"],
        errors="coerce",
    )

    if df["year"].isna().any():
        raise ValueError(
            "Invalid numeric values found in CPI 'year'."
        )

    df["year"] = df["year"].astype(int)

    # -----------------------------------------------------
    # Month number
    # -----------------------------------------------------

    month_map = {
        "January": 1,
        "February": 2,
        "March": 3,
        "April": 4,
        "May": 5,
        "June": 6,
        "July": 7,
        "August": 8,
        "September": 9,
        "October": 10,
        "November": 11,
        "December": 12,
    }

    df["month_number"] = (
        df["month"]
        .map(month_map)
    )

    if df["month_number"].isna().any():

        invalid_months = (
            df.loc[
                df["month_number"].isna(),
                "month",
            ]
            .unique()
            .tolist()
        )

        raise ValueError(
            f"Invalid CPI month values: {invalid_months}"
        )

    df["month_number"] = (
        df["month_number"]
        .astype(int)
    )

    # -----------------------------------------------------
    # CPI index
    # -----------------------------------------------------

    df["cpi_index"] = pd.to_numeric(
        df["index"],
        errors="coerce",
    )

    invalid_index = df["cpi_index"].isna()

    if invalid_index.any():

        logger.error(
            "Invalid CPI index values found:\n%s",
            df.loc[
                invalid_index,
                [
                    "year",
                    "month",
                    "state",
                    "sector",
                    "item",
                    "code",
                    "index",
                ],
            ],
        )

        raise ValueError(
            "Invalid numeric values found in CPI 'index'."
        )

    # -----------------------------------------------------
    # Inflation
    # -----------------------------------------------------

    df["inflation"] = pd.to_numeric(
        df["inflation"],
        errors="coerce",
    )

    # Missing inflation is allowed.

    # -----------------------------------------------------
    # Imputation
    # -----------------------------------------------------

    df["imputation"] = (
        df["imputation"]
        .fillna("")
        .astype(str)
        .str.strip()
    )

    # -----------------------------------------------------
    # Division code
    # -----------------------------------------------------

    # For item-level CPI records, the source 'code'
    # contains the complete classification code.
    #
    # Example:
    # 01.1.1.1.1.01
    #
    # Division code is the first component.

    df["division_code"] = (
        df["code"]
        .str.split(".")
        .str[0]
    )

    # -----------------------------------------------------
    # Record key
    # -----------------------------------------------------

    record_key_columns = [
        "base_year",
        "series",
        "year",
        "month_number",
        "state",
        "sector",
        "code",
    ]

    def create_record_key(
        row: pd.Series,
    ) -> str:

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

    # -----------------------------------------------------
    # Duplicate validation
    # -----------------------------------------------------

    duplicate_count = df.duplicated(
        subset=record_key_columns
    ).sum()

    logger.info(
        "CPI duplicate business records: %d",
        duplicate_count,
    )

    if duplicate_count > 0:

        raise ValueError(
            "Duplicate CPI business records detected."
        )

    # -----------------------------------------------------
    # Missing value report
    # -----------------------------------------------------

    logger.info(
        "CPI missing values:\n%s",
        df.isna().sum(),
    )

    # -----------------------------------------------------
    # Final column selection
    # -----------------------------------------------------

    df = df[
        [
            "base_year",
            "series",
            "year",
            "month",
            "month_number",
            "state",
            "sector",
            "division",
            "division_code",
            "group",
            "class",
            "sub_class",
            "item",
            "code",
            "cpi_index",
            "inflation",
            "imputation",
            "record_key",
        ]
    ]

    # -----------------------------------------------------
    # Sort
    # -----------------------------------------------------

    df = df.sort_values(
        [
            "year",
            "month_number",
            "state",
            "sector",
            "division",
            "group",
            "class",
            "sub_class",
            "item",
        ]
    ).reset_index(drop=True)

    logger.info(
        "CPI transformation completed: %d item-level rows.",
        len(df),
    )

    return df