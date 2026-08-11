"""
Load transformed CPI data into MySQL.
"""

from __future__ import annotations

import logging

import pandas as pd

from database.connection import get_connection


logger = logging.getLogger(__name__)

BATCH_SIZE = 10000

def load_cpi_data(
    df: pd.DataFrame,
) -> None:
    """
    Load transformed CPI data into fact_cpi.

    Uses record_key for idempotent loading.

    Parameters
    ----------
    df : pandas.DataFrame
        Transformed CPI data.
    """

    if df.empty:
        logger.warning(
            "Empty CPI dataframe received. Nothing to load."
        )
        return

    required_columns = [
        "base_year",
        "series",
        "year",
        "month",
        "month_number",
        "state",
        "sector",
        "division",
        "division_code",
        "group",
        "class",
        "sub_class",
        "item",
        "code",
        "cpi_index",
        "inflation",
        "imputation",
        "record_key",
    ]

    missing = set(required_columns) - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required CPI columns: {missing}"
        )

    conn = get_connection()
    cursor = conn.cursor()

    insert_query = """
        INSERT INTO fact_cpi (

            base_year,
            series,
            year,
            month,
            month_number,
            state,
            sector,
            division,
            division_code,
            `group`,
            `class`,
            sub_class,
            item,
            code,
            cpi_index,
            inflation,
            imputation,
            record_key

        )
        VALUES (

            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s

        )

        ON DUPLICATE KEY UPDATE

            cpi_index = VALUES(cpi_index),

            inflation = VALUES(inflation),

            imputation = VALUES(imputation)
    """

    records = []

    for _, row in df.iterrows():

        records.append(
            (
                row["base_year"],
                row["series"],
                row["year"],
                row["month"],
                row["month_number"],
                row["state"],
                row["sector"],
                row["division"],
                row["division_code"],
                row["group"],
                row["class"],
                row["sub_class"],
                row["item"],
                row["code"],
                row["cpi_index"],
                (
                    None
                    if pd.isna(row["inflation"])
                    else row["inflation"]
                ),
                (
                    None
                    if pd.isna(row["imputation"])
                    else row["imputation"]
                ),
                row["record_key"],
            )
        )





    try:

        total_records = len(records)

        for start in range(
                0,
                total_records,
                BATCH_SIZE,
        ):
            batch = records[
                start:start + BATCH_SIZE
            ]

            cursor.executemany(
                insert_query,
                batch,
            )

            conn.commit()

            logger.info(
                "CPI batch loaded: %d-%d of %d records.",
                start + 1,
                min(
                    start + BATCH_SIZE,
                    total_records,
                ),
                total_records,
            )

    except Exception:

        conn.rollback()

        logger.exception(
            "Failed to load CPI data."
        )

        raise

    finally:

        cursor.close()
        conn.close()
