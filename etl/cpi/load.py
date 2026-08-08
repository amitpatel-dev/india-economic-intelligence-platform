from database.connection import get_connection

def load_cpi_data(df):

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT into fact_cpi(
         
         base_year,
         series,
         year,
         month,
         state,
         sector,
         division,
         division_code,
         `group`,
         class,
         sub_class,
         item,
         cpi_index,
         inflation,
         imputation
    )
    
    VALUES(
       %s,%s,%s,%s,%s,%s,%s,%s,
       %s,%s,%s,%s,%s,%s,%s
    )
    
    ON DUPLICATE KEY UPDATE 
        
        cpi_index = VALUES(cpi_index),
        inflation = VALUES(inflation),
        imputation = VALUES(imputation);
    """

    columns = [
        "base_year",
        "series",
        "year",
        "month",
        "state",
        "sector",
        "division",
        "division_code",
        "group",
        "class",
        "sub_class",
        "item",
        "cpi_index",
        "inflation",
        "imputation"
    ]

    rows = df[columns].values.tolist()

    cursor.executemany(sql, rows)

    conn.commit()

    print(f"{cursor.rowcount} rows loaded")

    cursor.close()
    conn.close()
