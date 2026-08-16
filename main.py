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
    create_rbi_bop_table,
    create_rbi_forex_reserve_table,
    create_rbi_bop_components_table,
    create_nas_table,
)

from config.rbi_indicators import (
    RBI_TRADE_INDICATORS,
    RBI_FOREIGN_TRADE,
    RBI_BOP_INDICATORS,
    RBI_FOREX_INDICATORS,
    RBI_BOP_COMPONENT_INDICATORS,
)

#  WPI data modules imports.
from etl.wpi.extract import extract_wpi
from etl.wpi.transform import transform_wpi_data
from etl.wpi.load import load_wpi_data

# CPI data modules imports.
from etl.cpi.extract import extract_cpi_data
from etl.cpi.transform import transform_cpi_data
from etl.cpi.load import load_cpi_data

# IIP data modules imports.
from etl.iip.extract import (
    extract_iip_data,
    extract_iip_annual_data,)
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

# RBI Balance of Payment module.
from etl.rbi.bop_india.transform import transform_rbi_bop_data
from etl.rbi.bop_india.load import load_rbi_bop_data

# RBI Forex Reserve Module.
from etl.rbi.forex_reserve.transform import (
    transform_rbi_forex_reserve_data,
)
from etl.rbi.forex_reserve.load import (
    load_rbi_forex_reserve_data,
)

# RBI BOP Component Module.
from etl.rbi.bop_component.transform import transform_rbi_bop_components_data
from etl.rbi.bop_component.load import load_rbi_bop_components_data

# RBI NAS Module.
from etl.nas.extract import extract_nas_data
from etl.nas.transform import transform_nas_data
from etl.nas.load import load_nas_data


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

def run_cpi_pipeline() -> None:
    """
    Run the complete CPI ETL pipeline.

    Flow:
        Extract → Transform → Load
    """

    logger.info(
        "Starting CPI ETL pipeline."
    )

    try:

        # -------------------------------------------------
        # Create database table
        # -------------------------------------------------

        create_cpi_table()

        logger.info(
            "CPI table verified successfully."
        )

        # -------------------------------------------------
        # Extract
        # -------------------------------------------------

        raw_data = extract_cpi_data(
            start_year=2025,
            end_year=2025,
            base_year=2024,
            series="Current",
        )

        if raw_data.empty:

            logger.warning(
                "No CPI data extracted. "
                "Skipping transformation and loading."
            )

            return

        logger.info(
            "CPI extraction completed: %d rows.",
            len(raw_data),
        )

        # -------------------------------------------------
        # Transform
        # -------------------------------------------------

        cleaned_data = transform_cpi_data(
            raw_data
        )

        if cleaned_data.empty:

            logger.warning(
                "No CPI data remaining after transformation."
            )

            return

        logger.info(
            "CPI transformation completed: %d rows.",
            len(cleaned_data),
        )

        # -------------------------------------------------
        # Load
        # -------------------------------------------------

        load_cpi_data(
            cleaned_data
        )

        logger.info(
            "CPI ETL pipeline completed successfully."
        )

    except Exception:

        logger.exception(
            "CPI ETL pipeline failed."
        )

        raise


def run_iip_pipeline() -> None:
    """
    Run the complete IIP ETL pipeline.

    Processes both Monthly and Annual IIP data.

    Flow:

        Monthly:
        Extract → Transform → Load

        Annual:
        Extract → Transform → Load
    """

    logger.info(
        "Starting IIP ETL pipeline."
    )

    try:

        # -------------------------------------------------
        # Create database table
        # -------------------------------------------------

        logger.info(
            "Creating IIP database table..."
        )

        create_iip_table()

        logger.info(
            "IIP table verified successfully."
        )

        # =================================================
        # MONTHLY IIP
        # =================================================

        logger.info(
            "Starting Monthly IIP ETL..."
        )

        # -------------------------------------------------
        # Extract
        # -------------------------------------------------

        monthly_raw = extract_iip_data()

        if monthly_raw.empty:

            logger.warning(
                "No monthly IIP data extracted. "
                "Skipping monthly IIP load."
            )

        else:

            logger.info(
                "Monthly IIP extraction completed: "
                "%d rows.",
                len(monthly_raw),
            )

            # -------------------------------------------------
            # Transform
            # -------------------------------------------------

            monthly_cleaned = transform_iip_data(
                monthly_raw,
                frequency="Monthly",
            )

            if monthly_cleaned.empty:

                logger.warning(
                    "No monthly IIP data remaining "
                    "after transformation."
                )

            else:

                logger.info(
                    "Monthly IIP transformation completed: "
                    "%d rows.",
                    len(monthly_cleaned),
                )

                # -------------------------------------------------
                # Load
                # -------------------------------------------------

                load_iip_data(
                    monthly_cleaned
                )

                logger.info(
                    "Monthly IIP data loaded successfully."
                )

        # =================================================
        # ANNUAL IIP
        # =================================================

        logger.info(
            "Starting Annual IIP ETL..."
        )

        # -------------------------------------------------
        # Extract
        # -------------------------------------------------

        annual_raw = extract_iip_annual_data()

        if annual_raw.empty:

            logger.warning(
                "No annual IIP data extracted. "
                "Skipping annual IIP load."
            )

        else:

            logger.info(
                "Annual IIP extraction completed: "
                "%d rows.",
                len(annual_raw),
            )

            # -------------------------------------------------
            # Transform
            # -------------------------------------------------

            annual_cleaned = transform_iip_data(
                annual_raw,
                frequency="Annual",
            )

            if annual_cleaned.empty:

                logger.warning(
                    "No annual IIP data remaining "
                    "after transformation."
                )

            else:

                logger.info(
                    "Annual IIP transformation completed: "
                    "%d rows.",
                    len(annual_cleaned),
                )

                # -------------------------------------------------
                # Load
                # -------------------------------------------------

                load_iip_data(
                    annual_cleaned
                )

                logger.info(
                    "Annual IIP data loaded successfully."
                )

        logger.info(
            "IIP ETL pipeline completed successfully."
        )

    except Exception:

        logger.exception(
            "IIP ETL pipeline failed."
        )

        raise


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

def run_rbi_bop_pipeline():
    """
    Run RBI India's Overall Balance of Payments ETL pipeline.
    """

    logger.info(
        "Starting RBI BOP ETL pipeline..."
    )

    # -------------------------
    # Create target table
    # -------------------------

    create_rbi_bop_table()

    # -------------------------
    # Extract → Transform → Load
    # -------------------------

    for indicator_code, sub_indicator_code in RBI_BOP_INDICATORS:

        logger.info(
            "Processing RBI BOP indicator: %s",
            sub_indicator_code,
        )

        raw_data = extract_rbi_data(
            indicator_code=indicator_code,
            sub_indicator_code=sub_indicator_code,
            historical=True,
        )

        if raw_data.empty:
            logger.warning(
                "No data returned for RBI BOP indicator %s.",
                sub_indicator_code,
            )
            continue

        cleaned_data = transform_rbi_bop_data(
            raw_data
        )

        load_rbi_bop_data(
            cleaned_data
        )

    logger.info(
        "RBI BOP ETL pipeline completed successfully."
    )


def run_rbi_forex_reserve_pipeline():
    """
    Run RBI Foreign Exchange Reserve ETL pipeline.
    """

    logger.info(
        "Starting RBI Forex Reserve ETL pipeline..."
    )

    # -------------------------
    # Create target table
    # -------------------------

    create_rbi_forex_reserve_table()

    # -------------------------
    # Extract → Transform → Load
    # -------------------------

    for indicator_code, sub_indicator_code in RBI_FOREX_INDICATORS:

        logger.info(
            "Processing RBI Forex Reserve "
            "sub-indicator: %s",
            sub_indicator_code,
        )

        raw_data = extract_rbi_data(
            indicator_code=indicator_code,
            sub_indicator_code=sub_indicator_code,
            historical=True,
        )

        if raw_data.empty:

            logger.warning(
                "No Forex Reserve data returned "
                "for sub-indicator %s.",
                sub_indicator_code,
            )

            continue

        cleaned_data = (
            transform_rbi_forex_reserve_data(
                raw_data
            )
        )

        load_rbi_forex_reserve_data(
            cleaned_data
        )

    logger.info(
        "RBI Forex Reserve ETL pipeline "
        "completed successfully."
    )

def run_rbi_bop_components_pipeline():
    """
    Run RBI Key Components of India's Balance of Payments ETL pipeline.
    """

    logger.info(
        "Starting RBI BOP Components ETL pipeline..."
    )

    # -------------------------
    # Create target table
    # -------------------------

    create_rbi_bop_components_table()

    # -------------------------
    # Extract → Transform → Load
    # -------------------------

    for indicator_code, sub_indicator_code in RBI_BOP_COMPONENT_INDICATORS:


        logger.info(
            "Processing RBI BOP Components "
            "sub-indicator: %s",
            sub_indicator_code,
        )

        raw_data = extract_rbi_data(
            indicator_code=indicator_code,
            sub_indicator_code=sub_indicator_code,
            historical=True,
        )

        if raw_data.empty:
            logger.warning(
                "No BOP Components data returned "
                "for sub-indicator %s.",
                sub_indicator_code,
            )
            continue

        cleaned_data = (
            transform_rbi_bop_components_data(
                raw_data
            )
        )

        load_rbi_bop_components_data(
            cleaned_data
        )

    logger.info(
        "RBI BOP Components ETL pipeline "
        "completed successfully."
    )

def run_nas_pipeline() -> None:
    """
    Run the NAS ETL pipeline.

    Extracts Annual and Quarterly data for all
    selected NAS indicators, transforms the data,
    and loads it into MySQL.
    """

    logger.info(
        "Starting NAS ETL pipeline."
    )

    # -----------------------------------------------------
    # Create NAS table
    # -----------------------------------------------------

    create_nas_table()

    # -----------------------------------------------------
    # Extract
    # -----------------------------------------------------

    raw_data = extract_nas_data(
        frequencies=[1, 2]
    )

    if raw_data.empty:
        raise ValueError(
            "No NAS data extracted."
        )

    logger.info(
        "NAS extraction completed. "
        "Raw rows: %d",
        len(raw_data),
    )

    # -----------------------------------------------------
    # Transform
    # -----------------------------------------------------

    cleaned_data = transform_nas_data(
        raw_data
    )

    if cleaned_data.empty:
        raise ValueError(
            "No NAS data remaining after transformation."
        )

    logger.info(
        "NAS transformation completed. "
        "Cleaned rows: %d",
        len(cleaned_data),
    )

    # -----------------------------------------------------
    # Load
    # -----------------------------------------------------

    load_nas_data(
        cleaned_data
    )

    logger.info(
        "NAS ETL pipeline completed successfully."
    )


def main():

    try:
         logger.info("Starting India Economic Intelligence Platform ETL...")

         run_wpi_pipeline()
         run_iip_pipeline()
         run_rbi_trade_pipeline()
         run_rbi_foreign_trade_pipeline()
         run_rbi_bop_pipeline()
         run_rbi_forex_reserve_pipeline()
         run_rbi_bop_components_pipeline()
         run_nas_pipeline()
         run_cpi_pipeline()

         logger.info("All ETL pipelines completed successfully!")

    except Exception as e:
        logger.exception("ETL execution failed: %s", e)

if __name__ == "__main__":
    main()