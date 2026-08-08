import logging

import pandas as pd

logger = logging.getLogger(__name__)

MONTH_MAP = {"January": 1,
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

def transform_wpi_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and transform wpi data for loading into MySQL.
    """

    if df.empty:
        logger.warning("Empty dataframe returned from wpi data")

    df = df.copy()

    # --------------------------------------------------
    # Standardize column names
    # --------------------------------------------------

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # --------------------------------------------------
    # Rename columns
    # --------------------------------------------------

    df = df.rename(
        columns={
            "majorgroup": "major_group",
             "group": "group_name",
             "subgroup": "sub_group",
            "sub_subgroup": "sub_sub_group",
        }
    )

    # --------------------------------------------------
    # Month -> Month Number
    # --------------------------------------------------

    df["month_number"] = df["month"].map(MONTH_MAP)

    if df["month_number"].isna().any():
        raise ValueError(
            "Invalid month names found in WPI data."
        )

    df["month_number"] = df["month_number"].astype("int8")

    # --------------------------------------------------
    # Numeric conversions
    # --------------------------------------------------

    df["year"] = pd.to_numeric(df["year"], errors="coerce")

    if df["year"].isna().any():
        raise ValueError("Invalid years found in WPI data.")

    df["year"] = df["year"].astype("int16")

    df["index_value"] = pd.to_numeric(df["index_value"], errors="coerce")

    if df["index_value"].isna().any():
        raise ValueError("Invalid index values found in WPI data.")

    df["index_value"] = df["index_value"].astype("float")

    for col in df.columns:
        print(col, df[col].astype(str).str.len().max())

    # --------------------------------------------------
    # Column order
    # --------------------------------------------------

    wpi_key_columns = [
        "year",
        "month",
        "major_group",
        "group_name",
        "sub_group",
        "sub_sub_group",
        "item",
    ]

    for column in wpi_key_columns:
        df[column] = (
            df[column]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    df = df[
        [
            "year",
            "month",
            "month_number",
            "major_group",
            "group_name",
            "sub_group",
            "sub_sub_group",
            "item",
            "index_value",
        ]
    ]

    # --------------------------------------------------
    # Duplicate validation
    # --------------------------------------------------

    duplicates = df.duplicated().sum()

    logger.info(
        "Duplicate rows: %d",
        duplicates,
    )

    df = df.drop_duplicates()

    duplicates = df.duplicated(
        subset=[
            "year",
            "month",
            "major_group",
            "group_name",
            "sub_group",
            "sub_sub_group",
            "item",
        ]
    ).sum()

    print("Business key duplicates:", duplicates)

    # --------------------------------------------------
    # Missing value validation
    # --------------------------------------------------

    logger.info(
        "missing values: \n%s",
        df.isnull().sum(),
    )

    # --------------------------------------------------
    # Sorting
    # --------------------------------------------------

    df = (
         df.sort_values(
             by = [
                    "year",
                    "month_number",
                    "major_group",
                    "group_name",
                    "sub_group",
                    "item",
             ]
         )
        .reset_index(drop = True)
    )

    logger.info(
        "Successfully transformed %d WPI data.",
        len(df),
    )

    return df


