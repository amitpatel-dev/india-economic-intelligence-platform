"""
Load RBI Key Components of India's Balance of Payments data into MySQL.
"""

from __future__ import annotations

import logging

import pandas as pd

from database.connection import get_connection

logger = logging.getLogger(__name__)


def load_rbi_bop_components_data(
    df: pd.DataFrame,
) -> None:
    """
    Load cleaned RBI BOP Components data into MySQL.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned RBI BOP Components data.
    """

    if df.empty:
        logger.warning(
            "No RBI BOP Components data to load."
        )
        return

    # -------------------------
    # Validate required columns
    # -------------------------

    required_columns = [
        "indicator",
        "year",
        "components",
        "sub_components",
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
            f"Missing required BOP Components columns: {missing}"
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
        INSERT INTO fact_rbi_bop_components (
            indicator,
            year,
            components,
            sub_components,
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
        "components",
        "sub_components",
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
            "Successfully loaded %d RBI BOP Components records.",
            cursor.rowcount,
        )

    except Exception:

        conn.rollback()

        logger.exception(
            "Failed to load RBI BOP Components data."
        )

        raise

    finally:

        cursor.close()
        conn.close()