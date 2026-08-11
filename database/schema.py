from database.connection import get_connection

import logging
logger = logging.getLogger(__name__)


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


def create_rbi_bop_table() -> None:
    """
    Create the RBI India's Overall Balance of Payments fact table.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS fact_rbi_bop (

            id INT AUTO_INCREMENT PRIMARY KEY,

            indicator VARCHAR(100) NOT NULL,

            year VARCHAR(10) NOT NULL,

            bop_overall VARCHAR(100) NOT NULL,

            transaction_type VARCHAR(100) NOT NULL,

            value DECIMAL(18,2)  NULL,

            unit VARCHAR(30) NOT NULL,

            currency_type CHAR(3) NOT NULL,

            record_key CHAR(64) NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            UNIQUE KEY uq_rbi_bop_record_key (
                record_key
            ),

            INDEX idx_indicator (indicator),

            INDEX idx_year (year),

            INDEX idx_bop_overall (bop_overall),

            INDEX idx_transaction_type (
                transaction_type
            ),

            INDEX idx_currency (
                currency_type
            )

        );
        """
    )

    conn.commit()

    cursor.close()
    conn.close()


def create_rbi_forex_reserve_table() -> None:
    """
    Create the RBI Foreign Exchange Reserve fact table.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS fact_rbi_forex_reserve (

            id INT AUTO_INCREMENT PRIMARY KEY,

            indicator VARCHAR(100) NOT NULL,

            year VARCHAR(10) NOT NULL,

            month VARCHAR(20) NULL,

            foreign_exchange_reserve_type VARCHAR(100) NOT NULL,

            foreign_exchange_reserve_currency VARCHAR(50) NOT NULL,

            value DECIMAL(18,2) NULL,

            unit VARCHAR(30) NULL,

            record_key CHAR(64) NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            UNIQUE KEY uq_rbi_forex_reserve_record_key (
                record_key
            ),

            INDEX idx_indicator (indicator),

            INDEX idx_year (year),

            INDEX idx_month (month),

            INDEX idx_reserve_type (
                foreign_exchange_reserve_type
            ),

            INDEX idx_reserve_currency (
                foreign_exchange_reserve_currency
            )

        );
        """
    )

    conn.commit()

    cursor.close()
    conn.close()


def create_rbi_bop_components_table() -> None:
    """
    Create the RBI BOP Components fact table.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS fact_rbi_bop_components (

            id INT AUTO_INCREMENT PRIMARY KEY,

            indicator VARCHAR(100) NOT NULL,

            year VARCHAR(10) NOT NULL,

            components VARCHAR(150) NOT NULL,

            sub_components VARCHAR(150) NOT NULL,

            value DECIMAL(18,2) NULL,

            unit VARCHAR(30) NULL,

            currency_type CHAR(3) NOT NULL,

            record_key CHAR(64) NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            UNIQUE KEY uq_rbi_bop_components_record_key (
                record_key
            ),

            INDEX idx_indicator (indicator),

            INDEX idx_year (year),

            INDEX idx_components (components),

            INDEX idx_sub_components (
                sub_components
            ),

            INDEX idx_currency (
                currency_type
            )

        );
        """
    )

    conn.commit()

    cursor.close()
    conn.close()


def create_nas_table() -> None:
    """
    Create the NAS fact table.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS fact_nas (

            id INT AUTO_INCREMENT PRIMARY KEY,

            indicator_code INT NOT NULL,

            indicator VARCHAR(150) NOT NULL,

            base_year VARCHAR(10) NOT NULL,

            series VARCHAR(20) NOT NULL,

            year VARCHAR(10) NOT NULL,

            frequency VARCHAR(20) NOT NULL,

            revision VARCHAR(50) NOT NULL,

            industry VARCHAR(150) NULL,

            subindustry VARCHAR(150) NULL,

            institutional_sector VARCHAR(100) NULL,

            quarter VARCHAR(20) NULL,

            current_price DECIMAL(20,2) NULL,

            constant_price DECIMAL(20,2) NULL,

            unit VARCHAR(30) NOT NULL,

            record_key CHAR(64) NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            UNIQUE KEY uq_nas_record_key (
                record_key
            ),

            INDEX idx_indicator_code (
                indicator_code
            ),

            INDEX idx_indicator (
                indicator
            ),

            INDEX idx_year (
                year
            ),

            INDEX idx_frequency (
                frequency
            ),

            INDEX idx_revision (
                revision
            ),

            INDEX idx_industry (
                industry
            ),

            INDEX idx_subindustry (
                subindustry
            ),

            INDEX idx_institutional_sector (
                institutional_sector
            )

        );
        """
    )

    conn.commit()

    cursor.close()
    conn.close()


def create_cpi_table() -> None:
    """
    Create the RBI/MoSPI CPI fact table.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS fact_cpi (

            id INT AUTO_INCREMENT PRIMARY KEY,

            base_year VARCHAR(10) NOT NULL,

            series VARCHAR(20) NOT NULL,

            year INT NOT NULL,

            month VARCHAR(20) NOT NULL,

            month_number TINYINT NOT NULL,

            state VARCHAR(100) NOT NULL,

            sector VARCHAR(100) NOT NULL,

            division VARCHAR(150) NOT NULL,

            division_code VARCHAR(10) NOT NULL,

            `group` VARCHAR(150) NOT NULL,

            `class` VARCHAR(200) NOT NULL,

            sub_class VARCHAR(200) NOT NULL,

            item VARCHAR(255) NOT NULL,

            code VARCHAR(30) NOT NULL,

            cpi_index DECIMAL(10,2) NOT NULL,

            inflation DECIMAL(10,2) NULL,

            imputation VARCHAR(50) NULL,

            record_key CHAR(64) NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            UNIQUE KEY uq_cpi_record_key (
                record_key
            ),

            INDEX idx_cpi_year (
                year
            ),

            INDEX idx_cpi_month (
                month
            ),

            INDEX idx_cpi_month_number (
                month_number
            ),

            INDEX idx_cpi_state (
                state
            ),

            INDEX idx_cpi_sector (
                sector
            ),

            INDEX idx_cpi_division (
                division
            ),

            INDEX idx_cpi_item (
                item
            ),

            INDEX idx_cpi_code (
                code
            ),

            INDEX idx_cpi_series (
                series
            )

        );
        """
    )

    conn.commit()

    cursor.close()
    conn.close()

create_cpi_table()

logger.info("fact_cpi table created successfully.")