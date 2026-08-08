import pandas as pd
from sources.esankhyiki.wpi import fetch_wpi_data
from sources.esankhyiki.wpi  import get_latest_wpi_period

import logging
logger = logging.getLogger(__name__)


def extract_wpi(
        start_year: int = 2012,

) -> pd.DataFrame:
    """
       Extract monthly WPI data for a range of years.

       Parameters
       ----------
       start_year : int
           Starting calendar year.

       Returns
       -------
       pandas.DataFrame
    """

    all_data = []

    # WPI (base year 2011-12) monthly series begins in April 2012.
    first_wpi_year = 2012
    first_wpi_month = 4

    if start_year < first_wpi_year:
        raise ValueError(
            f"WPI monthly data starts from {first_wpi_year}."
        )

    latest_year, latest_month = get_latest_wpi_period()

    for year in range(start_year, latest_year + 1):

        first_month = (
            first_wpi_month
            if year == first_wpi_year
            else 1
        )

        last_month = latest_month if year == latest_year else 12

        for month in range(first_month, last_month + 1):

            try:
                df = fetch_wpi_data(
                    year=year,
                    month_code=month
                )

                if not df.empty:
                    all_data.append(df)
                    logger.info(
                        "Fetched %d-%02d (%d records)",
                        year,
                        month,
                        len(df)
                    )

            except Exception as e:
                logger.warning(
                    "Skipped %d-%02d: %s",
                    year,
                    month,
                    e
                )

    if not all_data:
        logger.warning("No WPI data extracted.")
        return pd.DataFrame()

    result = pd.concat(
        all_data,
        ignore_index=True,
    )

    logger.info(
        "Extracted %d WPI records.",
        len(result),
    )

    return result


raw = extract_wpi()

print(raw.shape)
print(raw["year"].min(), raw["year"].max())
print(raw["month"].unique())