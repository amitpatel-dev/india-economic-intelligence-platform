"""
Stores all API endpoint URLs used in the project.

This centralizes configuration so URLs can be updated
without modifying the API client.
"""

BASE_URL = "https://api.data.gov.in/resource/"

WPI_RESOURCE_ID = "239ac3d0-f08d-40d0-b03c-9b7a426a62d5"

MOSPI_BASE_URL =   "https://api.mospi.gov.in"

# Authentication

MOSPI_LOGIN = "/api/login"

# CPI APIs

CPI_INDEX = "/api/getCPIIndex"
CPI_ITEM = "/api/getCPIItem"