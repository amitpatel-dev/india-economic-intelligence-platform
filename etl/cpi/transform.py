import pandas as pd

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

def transform_cpi_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and prepare CPI data for loading.
    """

    df = df.copy()

    # Standardize column names.

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Convert numeric columns.
    df["month_number"] = df["month"].map(month_map)
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("int64")

    df["index"] = pd.to_numeric(df["index"], errors="coerce")

    df["inflation"] = pd.to_numeric(df["inflation"], errors="coerce")

    df = df.rename(columns={
        "code": "division_code",
        "index": "cpi_index"
    })



    # Remove duplicates rows
    df = df.drop_duplicates()

    return df