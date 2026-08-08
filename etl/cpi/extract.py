from sources.esankhyiki.cpi import fetch_cpi_data
from datetime import datetime

def extract_cpi():
    """
        Extract CPI data from eSankhyiki.
        """
    current_year = datetime.now().year

    return fetch_cpi_data(
        start_year=2025,
        end_year=current_year,
    )