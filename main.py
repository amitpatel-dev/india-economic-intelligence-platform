"""
The main program file
"""

from api.endpoints import WPI_RESOURCE_ID
from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data
from database.schema import create_wpi_table
from config.schemas import WPI_SCHEMA

def main():
    """ Run the complete ETL pipeline."""

    print("starting the ETL pipeline...")

    # Extract
    print("Extracting data...")
    records = extract_data(WPI_RESOURCE_ID)

    # Transform
    print("Transforming data...")
    df = transform_data(records, WPI_SCHEMA)

    # Create Table
    print("Creating database table...")
    create_wpi_table()
    print("Table created!")

    # Load Data
    print("Loading data into MySQL...")

    load_data(df)

    print("ETL pipeline completed successfully")

if __name__ == "__main__":
    main()