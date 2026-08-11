from database.connection import get_connection
import logging

logger = logging.getLogger(__name__)

def load_iip_data(df):

    if df.empty:
        logger.info("No IIP data to load.")
        return

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    
    INSERT INTO fact_iip(
             
             base_year, 
             year, 
             month, 
             month_number, 
             type, 
             category, 
             sub_category, 
             index_value, 
             growth_rate
        )
        
       VALUES(
            %s,%s,%s,%s,%s,
            %s,%s,%s,%s
       )
       
       ON DUPLICATE KEY UPDATE 
        
            index_value = VALUES(index_value),
            growth_rate = VALUES(growth_rate);
      """

    columns =[
           "base_year",
           "year",
           "month",
           "month_number",
           "type",
           "category",
           "sub_category",
           "index_value",
           "growth_rate"
       ]

    try:
        rows = list(df[columns].itertuples(index=False, name=None))

        cursor.executemany(sql, rows)

        conn.commit()

        logger.info(
            "%d IIP rows loaded.",
            cursor.rowcount,
        )

    finally:

        cursor.close()
        conn.close()