import logging

import pandas as pd

from database.connection import get_connection

logger = logging.getLogger(__name__)


def load_data(df: pd.DataFrame) -> None:
    """
    Load cleaned RBI trade data into MySQL.

    Parameters
    ----------
    df : pandas.DataFrame
        Cleaned RBI trade data.
    """

    if df.empty:
        logger.warning("No RBI data to load.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        INSERT INTO fact_rbi_trade_rupees(
            indicator,
            year,
            country_group,
            country_sub_group,
            countries,
            trade,
            value,
            unit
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
        "country_group",
        "country_sub_group",
        "countries",
        "trade",
        "value",
        "unit",
    ]

    rows = df[columns].values.tolist()

    try:

        cursor.executemany(sql, rows)

        conn.commit()

        logger.info(
            "Loaded %d RBI records.",
            cursor.rowcount,
        )

    finally:

        cursor.close()
        conn.close()