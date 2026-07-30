import esankhyiki
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
import pandas as pd
from datetime import datetime

current_year = datetime.now().year
current_month = datetime.now().month

def fetch_cpi_data(
        start_year: int = 2025,
        end_year= datetime.now().year,
        base_year: int=2024,
        series: str = "Current"
) -> pd.DataFrame:
    """
      Fetch monthly CPI data for a range of years.

      Parameters
      ----------
      start_year : int
          Starting year.

      end_year : int
          Ending year.

      base_year : int
          CPI base year.

      series : str
          Current or Back series.

      Returns
      -------
      pandas.DataFrame
      """
    all_data = []

    for year in range(start_year, end_year+1):

        max_month = 12

        if year == current_year:
            max_month = current_month

        for month in range(1, max_month+1):

            filters = {
                "base_year": base_year,
                "series": series,
                "year": year,
                "month_code": month
            }

            try:

                df = esankhyiki.get_data(
                    "CPI",
                    filters=filters,
                    format="dataframe"
                )

                if not df.empty:
                    all_data.append(df)

                    print(
                        f"✓ Downloaded {year} {df['month'].iloc[0]}"
                    )

            except Exception as e:
                print(f"Skipped {year}-{month:02d}: {e}")
                continue

    if not all_data:
        return pd.DataFrame()

    return pd.concat(
        all_data,
        ignore_index=True
    )

