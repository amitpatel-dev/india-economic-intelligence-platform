"""
The main program file
"""
import logging


from database.schema import (
    create_wpi_table,
    create_cpi_table,
    create_iip_table,
    create_rbi_trade_table,
    create_rbi_foreign_trade_table,
)

from config.rbi_indicators import (
    RBI_TRADE_INDICATORS,
    RBI_FOREIGN_TRADE,
)

#  WPI data modules imports.
from etl.wpi.extract import extract_wpi
from etl.wpi.transform import transform_wpi_data
from etl.wpi.load import load_wpi_data

# CPI data modules imports.
from etl.cpi.extract import extract_cpi
from etl.cpi.transform import transform_cpi_data
from etl.cpi.load import load_cpi_data

# IIP data modules imports.
from etl.iip.extract import extract_iip
from etl.iip.transform import transform_iip_data
from etl.iip.load import load_iip_data

# RBI data modules imports.
from etl.rbi.extract import extract_rbi_data
from etl.rbi.trade.transform import (
    transform_rbi_trade_data,
)
from etl.rbi.trade.load import (
    load_rbi_trade_data,
)

# RBI Foreign Trade
from etl.rbi.foreign_trade.transform import (
    transform_rbi_foreign_trade_data,
)
from etl.rbi.foreign_trade.load import (
    load_rbi_foreign_trade_data,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


def run_wpi_pipeline():

    logger.info("Starting the WPI ETL pipeline...")

    logger.info("Extracting WPI data...")
    raw_data = extract_wpi()

    logger.info("Transforming WPI data...")
    cleaned_data = transform_wpi_data(raw_data)

    logger.info("Creating WPI database table...")
    create_wpi_table()

    logger.info("Loading WPI data into MySQL...")
    load_wpi_data(cleaned_data)

    logger.info("WPI ETL pipeline completed successfully")


def run_cpi_pipeline():

    logger.info("starting the CPI ETL pipeline...")

    logger.info("Extracting CPI data...")
    raw_data = extract_cpi()

    logger.info("Transforming CPI data...")

    cleaned_data = transform_cpi_data(raw_data)

    logger.info("Creating CPI database table...")
    create_cpi_table()

    logger.info("Loading CPI data into MySQL...")
    load_cpi_data(cleaned_data)

    logger.info("CPI ETL pipeline completed successfully")


def run_iip_pipeline():

    logger.info("starting the IIP ETL pipeline...")

    logger.info("Extracting IIP data...")
    raw_data = extract_iip()

    logger.info("Transforming IIP data...")
    cleaned_data = transform_iip_data(raw_data)

    logger.info("Creating IIP database table...")
    create_iip_table()

    logger.info("Loading IIP data into MySQL...")
    load_iip_data(cleaned_data)

    logger.info("IIP ETL pipeline completed successfully")

def run_rbi_trade_pipeline() -> None:
    """
    Run RBI Direction of Foreign Trade ETL pipeline.
    """

    logger.info("Starting RBI Trade ETL pipeline...")

    create_rbi_trade_table()

    for indicator_code, sub_indicator_code in RBI_TRADE_INDICATORS:

        logger.info(
            "Processing Indicator=%d | Sub-indicator=%d",
            indicator_code,
            sub_indicator_code,
        )

        # Extract
        raw_data = extract_rbi_data(
            indicator_code=indicator_code,
            sub_indicator_code=sub_indicator_code,
            historical=True,
        )

        # Transform
        cleaned_data = transform_rbi_trade_data(
            raw_data
        )

        # Load
        load_rbi_trade_data(
            cleaned_data
        )

    logger.info(
        "RBI Trade ETL pipeline completed successfully."
    )


def run_rbi_foreign_trade_pipeline() -> None:
    """
    Run RBI India's Foreign Trade ETL pipeline.
    """

    logger.info(
        "Starting RBI Foreign Trade ETL pipeline..."
    )

    create_rbi_foreign_trade_table()

    for indicator_code, sub_indicator_code in RBI_FOREIGN_TRADE:

        logger.info(
            "Processing RBI Foreign Trade "
            "Indicator=%d | Sub-indicator=%d",
            indicator_code,
            sub_indicator_code,
        )

        # -------------------------
        # Extract
        # -------------------------

        raw_data = extract_rbi_data(
            indicator_code=indicator_code,
            sub_indicator_code=sub_indicator_code,
            historical=True,
        )

        # -------------------------
        # Transform
        # -------------------------

        cleaned_data = transform_rbi_foreign_trade_data(
            raw_data
        )

        logger.info(
            "Foreign Trade raw rows: %d",
            len(raw_data),
        )

        logger.info(
            "Foreign Trade cleaned rows: %d",
            len(cleaned_data),
        )

        # -------------------------
        # Load
        # -------------------------

        load_rbi_foreign_trade_data(
            cleaned_data
        )

    logger.info(
        "RBI Foreign Trade ETL pipeline "
        "completed successfully."
    )


def main():

    try:
         logger.info("Starting India Economic Intelligence Platform ETL...")

         run_wpi_pipeline()
         run_cpi_pipeline()
         run_iip_pipeline()
         run_rbi_trade_pipeline()
         run_rbi_foreign_trade_pipeline()

         logger.info("All ETL pipelines completed successfully!")

    except Exception as e:
        logger.exception("ETL execution failed: %s", e)

if __name__ == "__main__":
    main()