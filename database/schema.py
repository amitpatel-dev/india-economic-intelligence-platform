from database.connection import get_connection

def create_wpi_table():

        """Create WPI Primary Articles table if it doesn't exist."""

        connection = get_connection()

        cursor = connection.cursor()

        query_table = """
                   CREATE TABLE IF NOT EXISTS wpi_primary_articles (

                   Commodity VARCHAR(255) NOT NULL,

                   Commodity_Code VARCHAR(20) NOT NULL,

                   Weight DECIMAL(10,5) NOT NULL,

                   Month DATE NOT NULL,

                   WPI DECIMAL(10,2) NOT NULL,

                   PRIMARY KEY (Commodity_Code, Month)

              );
        """

        cursor.execute(query_table)

        connection.commit()

        cursor.close()

        connection.close()