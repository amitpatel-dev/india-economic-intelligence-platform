"""
The main program file
"""
import logging

from config.schemas import WPI_SCHEMA

from database.schema import (
    create_wpi_table,
    create_cpi_table,
)

from sources.datagov.endpoints import WPI_RESOURCE_ID

from etl.wpi.extract import extract_data
from etl.wpi.transform import transform_data
from etl.wpi.load import load_data

from etl.cpi.extract import extract
from etl.cpi.transform import transform
from etl.cpi.load import load


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def run_wpi_pipeline():

       """ Run the complete ETL pipeline."""

       logger.info("Starting WPI ETL pipeline...")

       # Extract
       logger.info("Extracting WPI data...")
       records = extract_data(WPI_RESOURCE_ID)

       # Transform
       logger.info("Transforming WPI data...")
       df = transform_data(records, WPI_SCHEMA)

       # Create Table
       logger.info("Creating WPI database table...")
       create_wpi_table()
       logger.info("WPI database Table created successfully!")

       # Load Data
       logger.info("Loading WPI data into MySQL...")

       load_data(df)

       logger.info("WPI ETL pipeline completed successfully")


def run_cpi_pipeline():

    logger.info("starting the CPI ETL pipeline...")

    logger.info("Extracting CPI data...")
    raw_data = extract()

    logger.info("Transforming CPI data...")

    cleaned_data = transform(raw_data)

    logger.info("Creating CPI database table...")
    create_cpi_table()

    logger.info("Loading CPI data into MySQL...")
    load(cleaned_data)

    logger.info("CPI ETL pipeline completed successfully")



def main():

    try:
         logger.info("Starting India Economic Intelligence Platform ETL...")

         run_wpi_pipeline()
         run_cpi_pipeline()

         logger.info("All ETL pipelines completed successfully!")

    except Exception as e:
        logger.exception("ETL execution failed: %s", e)

if __name__ == "__main__":
    main()