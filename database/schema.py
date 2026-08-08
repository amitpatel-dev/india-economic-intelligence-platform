from database.connection import get_connection

import logging
logger = logging.getLogger(__name__)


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
   logger.info("✓ fact_cpi table ready.")


def create_iip_table():

    """Create IIP table if it doesn't exist."""

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fact_iip (
            id INT AUTO_INCREMENT PRIMARY KEY ,
            
            base_year VARCHAR(20) NOT NULL,
            
            year SMALLINT NOT NULL,
            
            month VARCHAR(20) NOT NULL,
            month_number TINYINT NOT NULL,
            
            type VARCHAR(100) NOT NULL,
            
            category VARCHAR(100) NOT NULL,
            
            sub_category VARCHAR(255),
            
            index_value DECIMAL(10,2),
            
            growth_rate DECIMAL(10,2),
            
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            
            UNIQUE KEY uq_iip (
                base_year,
                year,
                month,
                type,
                category,
                sub_category
               
            ),
            
            INDEX idx_year (year),

            INDEX idx_month (month_number),

            INDEX idx_category (category),

            INDEX idx_type (type)
     )
     """)

    connection.commit()
    cursor.close()
    connection.close()
    logger.info("✓ fact_cpi table ready.")


def create_wpi_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fact_wpi (

        id INT AUTO_INCREMENT PRIMARY KEY,

        year SMALLINT NOT NULL,

        month VARCHAR(20) NOT NULL,
        month_number TINYINT NOT NULL,

        major_group VARCHAR(30) NOT NULL,

        group_name VARCHAR(80),

        sub_group VARCHAR(120),

        sub_sub_group VARCHAR(20),

        item VARCHAR(150),

        index_value DECIMAL(10,2) NOT NULL,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        UNIQUE KEY uq_wpi (
            year,
            month,
            major_group,
            group_name,
            sub_group,
            sub_sub_group,
            item
        ),

        INDEX idx_year (year),

        INDEX idx_month (month_number),

        INDEX idx_major_group (major_group),

        INDEX idx_group_name (group_name),

        INDEX idx_item (item)

    )
    """)

    conn.commit()

    cursor.close()
    conn.close()


def create_rbi_trade_table() -> None:
    """
    Create the RBI Direction of Foreign Trade fact table.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS fact_rbi_trade (

            id INT AUTO_INCREMENT PRIMARY KEY,

            indicator VARCHAR(100) NOT NULL,

            year VARCHAR(10) NOT NULL,

            country_group VARCHAR(100) NOT NULL,

            country_sub_group VARCHAR(100),

            countries VARCHAR(100),

            trade VARCHAR(20) NOT NULL,

            value DECIMAL(18,2) NOT NULL,

            unit VARCHAR(30) NOT NULL,

            currency_type CHAR(3) NOT NULL,
            
            source VARCHAR(20) DEFAULT 'RBI',
            
            record_key CHAR(64) NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            INDEX idx_indicator (indicator),

            INDEX idx_year (year),

            INDEX idx_country_group (country_group),

            INDEX idx_country (countries),

            INDEX idx_trade (trade),

            INDEX idx_currency (currency_type),
            
            UNIQUE KEY uq_rbi_trade_record_key (record_key)

        );
        """
    )

    conn.commit()

    cursor.close()
    conn.close()


def create_rbi_foreign_trade_table() -> None:
    """
    Create the RBI India's Foreign Trade fact table.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS fact_rbi_foreign_trade (

            id INT AUTO_INCREMENT PRIMARY KEY,

            indicator VARCHAR(100) NOT NULL,

            year VARCHAR(10) NOT NULL,

            month VARCHAR(20) NOT NULL,

            trade VARCHAR(20) NOT NULL,

            value DECIMAL(18,2) NOT NULL,

            unit VARCHAR(30) NOT NULL,

            currency_type CHAR(3) NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            UNIQUE KEY uq_rbi_foreign_trade (
                indicator,
                year,
                month,
                trade
            ),

            INDEX idx_indicator (indicator),

            INDEX idx_year (year),

            INDEX idx_month (month),

            INDEX idx_trade (trade),

            INDEX idx_currency (currency_type)

        );
        """
    )

    conn.commit()

    cursor.close()
    conn.close()