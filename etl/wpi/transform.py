import pandas as pd

def transform_data(records, schema=None):
    """
        Transforms raw API records into a cleaned DataFrame.

        Args:
            records (list[dict]): Records extracted from the API.
            schema (dict, optional): Expected schema for the dataset.

        Returns:
            pandas.DataFrame
        """

    if not records:
        raise ValueError("No records received from API.")

    if schema is None:
        raise ValueError("Schema must be provided.")

    df = pd.DataFrame(records)

    required_columns = schema["required_columns"]

    missing_columns = set(required_columns) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    df = df.rename(
        columns={
            "COMM_NAME": "Commodity",
            "COMM_CODE": "Commodity_Code",
            "COMM_WT": "Weight",
        }
    )

    value_columns = [
          column
          for column in df.columns
          if column.startswith("INDX")
    ]

    df = df.melt(
        id_vars=["Commodity",
                 "Commodity_Code",
                 "Weight"
        ],
        value_vars=value_columns,
        var_name="Month",
        value_name="WPI",
    )

    # datetime conversion.

    df['Month'] = (
        pd.to_datetime(
            df['Month'].str.replace('INDX',''),
            format='%m%Y'))

    # Weight to numeric.
    df['Weight'] = pd.to_numeric(df['Weight'], errors='coerce')

    # WPI to numeric.
    df['WPI'] = pd.to_numeric(df['WPI'], errors='coerce')

    # Handling missing values.
    # Remove rows with missing numeric values.
    df = df.dropna(subset=['Weight', 'WPI'])

    # Remove Duplicates.
    df = df.drop_duplicates()
    duplicate_count = df.duplicated().sum()

    print(f"Duplicate rows: {duplicate_count}")

    # Reset Index.
    df = df.reset_index(drop=True)

    print(df.dtypes)
    return df


