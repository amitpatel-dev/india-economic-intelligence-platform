from database.connection import get_connection

def load_data(df):
    """ Load transformed data into MySQL."""

    if df.empty:
        raise ValueError("Dataframe is empty")

    connection = get_connection()

    cursor = connection.cursor()

    query = """
    INSERT INTO wpi_primary_articles
    (
        Commodity,
        Commodity_Code,
        Weight,
        Month,
        WPI
    )
    VALUES
    (%s,%s,%s,%s,%s)
    
    ON DUPLICATE KEY UPDATE
    
    Commodity = VALUES(Commodity),
    Weight = VALUES(Weight),
    WPI = VALUES(WPI)
    """

    data = list(
        df[
            [ "Commodity",
              "Commodity_Code",
              "Weight",
              "Month",
              "WPI"
            ]
        ].itertuples(index=False, name=None)

    )
    cursor.executemany(query, data)
    connection.commit()

    cursor.close()
    connection.close()

