"""
Transform IIP data for loading into MySQL.

Supports both Monthly and Annual IIP data.
"""

from __future__ import annotations

import hashlib
import logging

import pandas as pd

logger = logging.getLogger(__name__)


def _create_record_key(row: pd.Series) -> str:
    """
    Create a deterministic SHA-256 key for an IIP record.
    """

    values = [
        str(row["base_year"]),
        str(row["frequency"]),
        str(row["year"]),
        str(row["month"]),
        str(row["type"]),
        str(row["category"]),
        str(row["sub_category"]),
    ]

    raw_key = "|".join(values)

    return hashlib.sha256(
        raw_key.encode("utf-8")
    ).hexdigest()


def transform_iip_data(
    df: pd.DataFrame,
    frequency: str,
) -> pd.DataFrame:
    """
    Transform raw IIP data for database loading.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw IIP data returned by eSankhyiki.

    frequency : str
        Either "Monthly" or "Annual".

    Returns
    -------
    pandas.DataFrame
        Cleaned and normalized IIP data.
    """

    if df.empty:
        logger.warning(
            "Empty IIP dataframe received."
        )
        return pd.DataFrame()

    frequency = frequency.strip().title()

    if frequency not in {"Monthly", "Annual"}:
        raise ValueError(
            "frequency must be either "
            "'Monthly' or 'Annual'."
        )

    df = df.copy()

    logger.info(
        "Starting IIP transformation: "
        "%s, %d raw rows.",
        frequency,
        len(df),
    )

    # -------------------------------------------------
    # Validate raw columns
    # -------------------------------------------------

    common_columns = {
        "base_year",
        "year",
        "type",
        "category",
        "sub_category",
        "index",
        "growth_rate",
    }

    missing = common_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required IIP columns: {missing}"
        )

    if frequency == "Monthly":

        if "month" not in df.columns:
            raise ValueError(
                "Monthly IIP data must contain "
                "'month' column."
            )

    # -------------------------------------------------
    # Standardize text columns
    # -------------------------------------------------

    text_columns = [
        "base_year",
        "type",
        "category",
        "sub_category",
    ]

    for column in text_columns:

        df[column] = (
            df[column]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    # -------------------------------------------------
    # Normalize year
    # -------------------------------------------------

    df["year"] = (
        df["year"]
        .astype(str)
        .str.strip()
    )

    # -------------------------------------------------
    # Normalize numeric values
    # -------------------------------------------------

    df["index_value"] = pd.to_numeric(
        df["index"],
        errors="coerce",
    )

    df["growth_rate"] = pd.to_numeric(
        df["growth_rate"],
        errors="coerce",
    )

    # -------------------------------------------------
    # Handle Monthly / Annual dimensions
    # -------------------------------------------------

    if frequency == "Monthly":

        df["month"] = (
            df["month"]
            .fillna("")
            .astype(str)
            .str.strip()
        )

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
                "Invalid IIP month values: "
                f"{invalid_months}"
            )

    else:

        # Annual IIP has no month dimension.

        df["month"] = None
        df["month_number"] = None

    # -------------------------------------------------
    # Add frequency
    # -------------------------------------------------

    df["frequency"] = frequency

    # -------------------------------------------------
    # Remove duplicate records
    # -------------------------------------------------

    before = len(df)

    duplicate_columns = [
        "base_year",
        "frequency",
        "year",
        "month",
        "type",
        "category",
        "sub_category",
    ]

    df = df.drop_duplicates(
        subset=duplicate_columns
    ).copy()

    duplicates_removed = before - len(df)

    logger.info(
        "Removed %d duplicate IIP records.",
        duplicates_removed,
    )

    # -------------------------------------------------
    # Create deterministic record key
    # -------------------------------------------------

    df["record_key"] = df.apply(
        _create_record_key,
        axis=1,
    )

    # -------------------------------------------------
    # Final columns
    # -------------------------------------------------

    final_columns = [
        "base_year",
        "frequency",
        "year",
        "month",
        "month_number",
        "type",
        "category",
        "sub_category",
        "index_value",
        "growth_rate",
        "record_key",
    ]

    result = df[final_columns].copy()

    logger.info(
        "IIP transformation completed. "
        "Cleaned rows: %d",
        len(result),
    )

    return result

