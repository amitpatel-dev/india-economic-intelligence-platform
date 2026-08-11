"""
Load RBI Foreign Exchange Reserve data into MySQL.
"""

from __future__ import annotations

import logging

import pandas as pd

from database.connection import get_connection

logger = logging.getLogger(__name__)


def load_rbi_forex_reserve_data(
    df: pd.DataFrame,
) -> None:
    """
    Load cleaned RBI Foreign Exchange Reserve data into MySQL.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned RBI Foreign Exchange Reserve data.
    """

    if df.empty:
        logger.warning(
            "No RBI Forex Reserve data to load."
        )
        return

    # -------------------------
    # Validate required columns
    # -------------------------

    required_columns = [
        "indicator",
        "year",
        "month",
        "foreign_exchange_reserve_type",
        "foreign_exchange_reserve_currency",
        "value",
        "unit",
        "record_key",
    ]

    missing = (
        set(required_columns)
        - set(df.columns)
    )

    if missing:
        raise ValueError(
            f"Missing required Forex Reserve columns: {missing}"
        )

    # -------------------------
    # Database connection
    # -------------------------

    conn = get_connection()
    cursor = conn.cursor()

    # -------------------------
    # Insert / Update
    # -------------------------

    sql = """
        INSERT INTO fact_rbi_forex_reserve (
            indicator,
            year,
            month,
            foreign_exchange_reserve_type,
            foreign_exchange_reserve_currency,
            value,
            unit,
            record_key
        )
        VALUES (
            %s, %s, %s, %s,
            %s, %s, %s, %s
        )
        ON DUPLICATE KEY UPDATE

            value = VALUES(value),
            unit = VALUES(unit);

    """

    columns = [
        "indicator",
        "year",
        "month",
        "foreign_exchange_reserve_type",
        "foreign_exchange_reserve_currency",
        "value",
        "unit",
        "record_key",
    ]

    rows = df[columns].values.tolist()

    try:

        cursor.executemany(
            sql,
            rows,
        )

        conn.commit()

        logger.info(
            "Successfully loaded %d RBI Forex Reserve records.",
            cursor.rowcount,
        )

    except Exception:

        conn.rollback()

        logger.exception(
            "Failed to load RBI Forex Reserve data."
        )

        raise

    finally:

        cursor.close()
        conn.close()