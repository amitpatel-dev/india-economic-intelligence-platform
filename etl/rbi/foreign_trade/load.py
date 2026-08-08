"""
Load RBI India's Foreign Trade data into MySQL.
"""

from __future__ import annotations

import logging

import pandas as pd

from database.connection import get_connection

logger = logging.getLogger(__name__)


def load_rbi_foreign_trade_data(
    df: pd.DataFrame,
) -> None:
    """
    Load cleaned RBI Foreign Trade data into MySQL.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned RBI Foreign Trade data.
    """

    if df.empty:
        logger.warning(
            "No RBI Foreign Trade data to load."
        )
        return

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        INSERT INTO fact_rbi_foreign_trade (
            indicator,
            year,
            month,
            trade,
            value,
            unit,
            currency_type
        )
        VALUES (
            %s, %s, %s, %s,
            %s, %s, %s
        )
        ON DUPLICATE KEY UPDATE

            value = VALUES(value),
            unit = VALUES(unit),
            currency_type = VALUES(currency_type);
    """

    columns = [
        "indicator",
        "year",
        "month",
        "trade",
        "value",
        "unit",
        "currency_type",
    ]

    rows = df[columns].values.tolist()

    try:

        cursor.executemany(
            sql,
            rows,
        )

        conn.commit()

        logger.info(
            "Successfully loaded %d RBI Foreign Trade records.",
            cursor.rowcount,
        )

    except Exception:

        conn.rollback()

        logger.exception(
            "Failed to load RBI Foreign Trade data."
        )

        raise

    finally:

        cursor.close()
        conn.close()