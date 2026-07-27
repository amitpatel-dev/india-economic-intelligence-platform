import esankhyiki
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def fetch_cpi_data(base_year=2024, series="Current"):
    """
    Fetch CPI data from the official eSankhyiki platform.

    Parameters
    ----------
    base_year : int
        CPI base year.

    series : str
        Current or Back.

    Returns
    -------
    pandas.DataFrame
    """

    filters = {
        "base_year": base_year,
        "series": series
    }

    df = esankhyiki.get_data(
        "CPI",
        filters=filters,
        format="dataframe"
    )

    return df