"""
This centralizes configuration so URLs can be updated
without modifying the API client.
"""

from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Read configuration values
API_KEY = os.getenv("WPI_API_KEY")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT", 3306)
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
MOSPI_EMAIL = os.getenv("MOSPI_EMAIL")

MOSPI_PASSWORD = os.getenv("MOSPI_PASSWORD")

# Validate required variables.
if API_KEY is None:
       raise ValueError("API_KEY is missing from environment variables.")