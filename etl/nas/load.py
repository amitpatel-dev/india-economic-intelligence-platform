"""
Load NAS data into MySQL.
"""

from __future__ import annotations

import logging

import pandas as pd

from database.connection import get_connection

logger = logging.getLogger(__name__)


def load_nas_data(
    df: pd.DataFrame,
) -> None:
    """
    Load transformed NAS data into fact_nas.

    Uses record_key to make the load idempotent.
    """

    if df.empty:
        logger.warning(
            "Empty NAS dataframe received. Nothing to load."
        )
        return

    required_columns = [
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

    missing = (
        set(required_columns)
        - set(df.columns)
    )

    if missing:
        raise ValueError(
            f"Missing required NAS columns: {missing}"
        )

    conn = get_connection()
    cursor = conn.cursor()

    insert_query = """
        INSERT INTO fact_nas (

            indicator_code,
            indicator,
            base_year,
            series,
            year,
            frequency,
            revision,
            industry,
            subindustry,
            institutional_sector,
            quarter,
            current_price,
            constant_price,
            unit,
            record_key

        )
        VALUES (

            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s

        )

        ON DUPLICATE KEY UPDATE

            indicator_code = VALUES(indicator_code),
            indicator = VALUES(indicator),
            base_year = VALUES(base_year),
            series = VALUES(series),
            year = VALUES(year),
            frequency = VALUES(frequency),
            revision = VALUES(revision),
            industry = VALUES(industry),
            subindustry = VALUES(subindustry),
            institutional_sector = VALUES(institutional_sector),
            quarter = VALUES(quarter),
            current_price = VALUES(current_price),
            constant_price = VALUES(constant_price),
            unit = VALUES(unit);
    """

    records = []

    for row in df.itertuples(index=False):

        records.append(
            (
                row.indicator_code,
                row.indicator,
                row.base_year,
                row.series,
                row.year,
                row.frequency,
                row.revision,
                row.industry or None,
                row.subindustry or None,
                row.institutional_sector or None,
                row.quarter or None,
                (
                    None
                    if pd.isna(row.current_price)
                    else row.current_price
                ),
                (
                    None
                    if pd.isna(row.constant_price)
                    else row.constant_price
                ),
                row.unit,
                row.record_key,
            )
        )

    try:

        cursor.executemany(
            insert_query,
            records,
        )

        conn.commit()

        logger.info(
            "NAS data loaded successfully. "
            "Processed %d records.",
            len(records),
        )

    except Exception:

        conn.rollback()

        logger.exception(
            "Failed to load NAS data."
        )

        raise

    finally:

        cursor.close()
        conn.close()