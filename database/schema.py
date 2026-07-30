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


def create_cpi_table():
   """Create CPI table if it doesn't exist."""

   connection = get_connection()
   cursor = connection.cursor()

   cursor.execute("""
   CREATE TABLE IF NOT EXISTS fact_cpi (
        
        ID INT AUTO_INCREMENT PRIMARY KEY ,
        
        base_year SMALLINT NOT NULL,
        series VARCHAR(20) NOT NULL,
        
        year SMALLINT NOT NULL,
        month VARCHAR(20) NOT NULL,
        
        state VARCHAR(100) NOT NULL,
        sector VARCHAR(20) NOT NULL,
        
        division VARCHAR(200) NOT NULL,
        division_code VARCHAR(20),
        
        `group` VARCHAR(200),
        class VARCHAR(255),
        sub_class VARCHAR(255),
        item VARCHAR(255),
        
        cpi_index DECIMAL(10,2),
        inflation DECIMAL(10,2),
        
        imputation VARCHAR(50),
        
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        
         UNIQUE KEY uq_cpi (
             year,
             month,
             state,
             sector,
             division_code
        )
   )
   """)
   connection.commit()
   cursor.close()
   connection.close()
   print("✓ fact_cpi table ready.")