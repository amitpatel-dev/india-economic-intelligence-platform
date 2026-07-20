import pandas as pd
from config.schemas import WPI_SCHEMA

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
            f"Missing required columns: {', '.join(sorted(missing_columns))}"
        )
    return df