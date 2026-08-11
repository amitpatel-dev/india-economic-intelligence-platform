"""
Load RBI India's Overall Balance of Payments data into MySQL.
"""

from __future__ import annotations

import logging

import pandas as pd

from database.connection import get_connection

logger = logging.getLogger(__name__)


def load_rbi_bop_data(
    df: pd.DataFrame,
) -> None:
    """
    Load cleaned RBI BOP data into MySQL.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned RBI BOP data.
    """

    if df.empty:
        logger.warning(
            "No RBI BOP data to load."
        )
        return

    # -------------------------
    # Validate required columns
    # -------------------------

    required_columns = [
        "indicator",
        "year",
        "bop_overall",
        "transaction_type",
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
            f"Missing required BOP columns: {missing}"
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
        INSERT INTO fact_rbi_bop (
            indicator,
            year,
            bop_overall,
            transaction_type,
            value,
            unit,
            currency_type,
            record_key
        )
        VALUES (
            %s, %s, %s, %s,
            %s, %s, %s, %s
        )
        ON DUPLICATE KEY UPDATE

            value = VALUES(value),
            unit = VALUES(unit),
            currency_type = VALUES(currency_type);
    """

    columns = [
        "indicator",
        "year",
        "bop_overall",
        "transaction_type",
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
            "Successfully loaded %d RBI BOP records.",
            cursor.rowcount,
        )

    except Exception:

        conn.rollback()

        logger.exception(
            "Failed to load RBI BOP data."
        )

        raise

    finally:

        cursor.close()
        conn.close()