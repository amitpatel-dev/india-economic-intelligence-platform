import logging

import pandas as pd

logger = logging.getLogger(__name__)


def transform_rbi_trade_rupees_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and prepare RBI trade data for loading.

    Parameters
    ----------
    df : pandas.DataFrame
        Raw RBI data.

    Returns
    -------
    pandas.DataFrame
        Cleaned RBI data.
    """

    if df.empty:
        logger.warning("Empty dataframe returned from RBI data")

    df = df.copy()

    # -------------------------
    # Standardize column names
    # -------------------------

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # -------------------------
    # Validate schema
    # -------------------------

    required_columns = {
        "indicator",
        "year",
        "country_group",
        "country_sub_group",
        "countries",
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
    # Convert numeric columns
    # -------------------------

    df["value"] = pd.to_numeric(
        df["value"],
        errors="coerce",
    )

    if df["value"].isna().any():
        raise ValueError(
            "Invalid values found in 'value' column."
        )

    df["value"] = df["value"].astype("float64")

    # -------------------------
    # Remove duplicates
    # -------------------------

    duplicates = df.duplicated().sum()

    logger.info(
        "Duplicate rows: %d",
        duplicates,
    )

    df = df.drop_duplicates()

    # -------------------------
    # Missing values
    # -------------------------

    logger.info(
        "Missing values:\n%s",
        df.isnull().sum(),
    )

    # -------------------------
    # Sort data
    # -------------------------

    df = df.sort_values(
        by=[
            "year",
            "trade",
            "country_group",
            "country_sub_group",
            "countries",
        ]
    ).reset_index(drop=True)

    return df


