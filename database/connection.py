import mysql.connector
import config.config as config

def get_connection():
    """Create and return a MySQL database connection."""

    connection = mysql.connector.connect(
        host = config.DB_HOST,
        port = config.DB_PORT,
        user = config.DB_USER,
        password = config.DB_PASSWORD,
        database = config.DB_NAME
    )

    return connection