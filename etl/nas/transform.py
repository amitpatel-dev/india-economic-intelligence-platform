"""
Transform NAS data.

Cleans, validates, standardizes, and prepares NAS data
for loading into the fact_nas table.
"""

from __future__ import annotations

import hashlib
import logging

import pandas as pd


logger = logging.getLogger(__name__)


def transform_nas_data(
    df: pd.DataFrame,
) -> pd.DataFrame:
    """
    Transform raw NAS data into database-ready format.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw NAS data.

    Returns
    -------
    pandas.DataFrame
        Transformed NAS data.
    """

    if df.empty:

        logger.warning(
            "Empty NAS dataframe received."
        )

        return df

    df = df.copy()

    logger.info(
        "Starting NAS transformation: %d rows.",
        len(df),
    )

    # -----------------------------------------------------
    # Standardize column names
    # -----------------------------------------------------

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    logger.info(
        "NAS source columns: %s",
        df.columns.tolist(),
    )

    # -----------------------------------------------------
    # Required source columns
    # -----------------------------------------------------

    required_columns = [
        "indicator_code",
        "base_year",
        "series",
        "year",
        "indicator",
        "frequency",
        "revision",
        "current_price",
        "constant_price",
        "unit",
    ]

    missing = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing:

        raise ValueError(
            f"Missing required NAS columns: {missing}"
        )

    # -----------------------------------------------------
    # Optional NAS dimensions
    #
    # Not every NAS indicator has these dimensions.
    # -----------------------------------------------------

    optional_columns = [
        "industry",
        "subindustry",
        "institutional_sector",
        "quarter",
    ]

    for column in optional_columns:

        if column not in df.columns:

            df[column] = None

    # -----------------------------------------------------
    # Indicator code
    # -----------------------------------------------------

    df["indicator_code"] = pd.to_numeric(
        df["indicator_code"],
        errors="coerce",
    )

    if df["indicator_code"].isna().any():

        raise ValueError(
            "Invalid NAS indicator_code values."
        )

    df["indicator_code"] = (
        df["indicator_code"].astype(int)
    )

    # -----------------------------------------------------
    # String columns
    # -----------------------------------------------------

    string_columns = [
        "indicator",
        "base_year",
        "series",
        "year",
        "frequency",
        "revision",
        "unit",
        "industry",
        "subindustry",
        "institutional_sector",
        "quarter",
    ]

    for column in string_columns:

        df[column] = (
            df[column]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    # -----------------------------------------------------
    # Convert empty optional dimensions back to None
    # -----------------------------------------------------

    optional_columns = [
        "industry",
        "subindustry",
        "institutional_sector",
        "quarter",
    ]

    for column in optional_columns:

        df[column] = df[column].replace(
            {
                "": None,
                "nan": None,
                "None": None,
            }
        )

    # -----------------------------------------------------
    # Numeric measures
    # -----------------------------------------------------

    df["current_price"] = pd.to_numeric(
        df["current_price"],
        errors="coerce",
    )

    df["constant_price"] = pd.to_numeric(
        df["constant_price"],
        errors="coerce",
    )

    # -----------------------------------------------------
    # Record key
    # -----------------------------------------------------

    record_key_columns = [
        "indicator_code",
        "base_year",
        "series",
        "year",
        "frequency",
        "revision",
        "industry",
        "subindustry",
        "institutional_sector",
        "quarter",
    ]

    def create_record_key(
        row: pd.Series,
    ) -> str:

        raw = "|".join(
            "" if pd.isna(row[column])
            else str(row[column])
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
        "NAS duplicate business records: %d",
        duplicate_count,
    )

    if duplicate_count > 0:

        raise ValueError(
            "Duplicate NAS business records detected."
        )

    # -----------------------------------------------------
    # Final column order
    # -----------------------------------------------------

    df = df[
        [
            "indicator_code",
            "indicator",
            "base_year",
            "series",
            "year",
            "frequency",
            "revision",
            "industry",
            "subindustry",
            "institutional_sector",
            "quarter",
            "current_price",
            "constant_price",
            "unit",
            "record_key",
        ]
    ]

    logger.info(
        "NAS transformation completed: %d rows.",
        len(df),
    )

    return df


