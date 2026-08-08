"""
Load RBI Direction of Foreign Trade data into MySQL.
"""

from __future__ import annotations

import logging

import pandas as pd

from database.connection import get_connection

logger = logging.getLogger(__name__)


def load_rbi_trade_data(
    df: pd.DataFrame,
) -> None:
    """
    Load cleaned RBI Trade data into MySQL.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned RBI Trade data.
    """

    if df.empty:
        logger.warning(
            "No RBI Trade data to load."
        )
        return

    # -------------------------
    # Validate required columns
    # -------------------------

    required_columns = [
        "indicator",
        "year",
        "country_group",
        "country_sub_group",
        "countries",
        "trade",
        "value",
        "unit",
        "currency_type",
        "record_key",
    ]

    missing = (
        set(required_columns)
        - set(df.columns)
    )

    if missing:
        raise ValueError(
            f"Missing required columns for RBI Trade load: {missing}"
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
        INSERT INTO fact_rbi_trade (
            indicator,
            year,
            country_group,
            country_sub_group,
            countries,
            trade,
            value,
            unit,
            currency_type,
            record_key
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
        ON DUPLICATE KEY UPDATE

            value = VALUES(value),
            unit = VALUES(unit),
            currency_type = VALUES(currency_type);
    """

    columns = [
        "indicator",
        "year",
        "country_group",
        "country_sub_group",
        "countries",
        "trade",
        "value",
        "unit",
        "currency_type",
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
            "Successfully loaded %d RBI Trade records.",
            cursor.rowcount,
        )

    except Exception:

        conn.rollback()

        logger.exception(
            "Failed to load RBI Trade data."
        )

        raise

    finally:

        cursor.close()
        conn.close()