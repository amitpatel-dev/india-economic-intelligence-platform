# 🔌 API Documentation

## Overview

The India Economic Intelligence Platform integrates official Indian economic
data through government data sources and reusable source connectors.

The current implementation primarily uses the **eSankhyiki ecosystem** and
RBI data sources.

---

## eSankhyiki

### Purpose

eSankhyiki provides the following economic datasets used by the platform:

- Consumer Price Index (CPI)
- Wholesale Price Index (WPI)
- Index of Industrial Production (IIP)
- National Accounts Statistics (NAS)

### Access Method

Official `esankhyiki` Python package.

### Implementation

```text
sources/esankhyiki/
├── cpi.py
├── iip.py
├── nas.py
├── rbi.py
└── wpi.py

CPI

Dataset: Consumer Price Index

Connector:

        sources/esankhyiki/cpi.py

Access:

esankhyiki.get_data(
    "CPI",
    filters={...},
    format="dataframe"
)

Main capabilities:

 ● Year and month filtering
 ● State and sector filtering
 ● Hierarchical classification
 ● Pagination
 ● Item-level extraction

WPI

Dataset: Wholesale Price Index

Connector:

       sources/esankhyiki/wpi.py

WPI currently uses the eSankhyiki source connector.

Historical: WPI was initially implemented using data.gov.in.
The current WPI pipeline uses eSankhyiki.

IIP

Dataset: Index of Industrial Production

Connector:

        sources/esankhyiki/iip.py

IIP data is retrieved through the eSankhyiki source layer and passed to
the corresponding ETL pipeline.

NAS

Dataset: National Accounts Statistics

Connector:

         sources/esankhyiki/nas.py

The connector supports parameters such as:

 ● Indicator
 ● Base year
 ● Series
 ● Frequency
 ● Year
 ● Industry
 ● Sub-industry
 ● Institutional sector
 ● Revision
 ● Quarter
 ● Pagination

Annual and quarterly observations are handled according to the availability
of the selected NAS indicator.

RBI

RBI-related datasets are handled through the project's RBI source connector.

Connector:

       sources/esankhyiki/rbi.py

The RBI ETL layer currently contains:

etl/rbi/
├── bop_component/
├── bop_india/
├── foreign_trade/
├── forex_reserve/
└── trade/
Legacy Source
data.gov.in

The project previously used data.gov.in for WPI.

Historical implementation:

sources/datagov/
├── client.py
├── endpoints.py
└── wpi.py

This is not the current WPI source architecture.

Source → ETL Integration
Government Data Source
          ↓
    Source Connector
          ↓
      ETL Extract
          ↓
       Transform
          ↓
         Load
          ↓
        MySQL

Source-specific API logic remains inside the sources/ layer, while
dataset-specific processing is implemented inside the corresponding etl/
pipeline.

Related Documentation
 ● [Setup Guide](docs/setup_guide.md)
 ● [Architecture](docs/architecture.md)
 ● [Database Schema](docs/database_schema.md)