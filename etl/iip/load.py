from __future__ import annotations

import logging

import pandas as pd

from database.connection import get_connection

logger = logging.getLogger(__name__)


def load_iip_data(
    df: pd.DataFrame,
) -> None:

    if df.empty:
        logger.info(
            "No IIP data to load."
        )
        return

    required_columns = [
        "base_year",
        "frequency",
        "year",
        "month",
        "month_number",
        "type",
        "category",
        "sub_category",
        "index_value",
        "growth_rate",
        "record_key",
    ]

    missing = (
        set(required_columns)
        - set(df.columns)
    )

    if missing:
        raise ValueError(
            f"Missing required IIP columns: {missing}"
        )

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        INSERT INTO fact_iip (

            base_year,
            frequency,
            year,
            month,
            month_number,
            type,
            category,
            sub_category,
            index_value,
            growth_rate,
            record_key
        )
        VALUES (
            %s, %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )

        ON DUPLICATE KEY UPDATE

            index_value = VALUES(index_value),
            growth_rate = VALUES(growth_rate);
    """

    columns = [
        "base_year",
        "frequency",
        "year",
        "month",
        "month_number",
        "type",
        "category",
        "sub_category",
        "index_value",
        "growth_rate",
        "record_key",
    ]

    try:

        rows = []

        for row in df[columns].itertuples(
            index=False,
            name=None,
        ):

            rows.append(
                tuple(
                    None if pd.isna(value)
                    else value
                    for value in row
                )
            )

        cursor.executemany(
            sql,
            rows,
        )

        conn.commit()

        logger.info(
            "%d IIP rows processed.",
            cursor.rowcount,
        )

    except Exception:

        conn.rollback()

        logger.exception(
            "Failed to load IIP data."
        )

        raise

    finally:

        cursor.close()
        conn.close()

