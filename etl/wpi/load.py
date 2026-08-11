from database.connection import get_connection
import logging

logger = logging.getLogger(__name__)


def load_wpi_data(df):
    if df.empty:
        logger.warning("No WPI data to load.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    sql = """

    INSERT INTO fact_wpi(

             year,
             month,
             month_number,
             major_group,
             group_name,
             sub_group,
             sub_sub_group,
             item,
             index_value
        )

       VALUES(
            %s,%s,%s,%s,%s,
            %s,%s,%s,%s
       )

       ON DUPLICATE KEY UPDATE 

            index_value = VALUES(index_value);
      """

    columns = [
        "year",
        "month",
        "month_number",
        "major_group",
        "group_name",
        "sub_group",
        "sub_sub_group",
        "item",
        "index_value"
    ]

    try:
        rows = list(df[columns].itertuples(index=False, name=None))

        cursor.executemany(sql, rows)

        conn.commit()

        logger.info(
            "%d WPI rows loaded.",
            cursor.rowcount,
        )

    finally:

        cursor.close()
        conn.close()

