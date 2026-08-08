
# 📈 🇮🇳 India Economic Intelligence Platform

![Project](https://img.shields.io/badge/Project-India%20Economic%20Intelligence%20Platform-0A66C2)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)
![ETL](https://img.shields.io/badge/Architecture-ETL-blue)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)

## 📝 Project Description

A modular **Data Engineering** and **Business Intelligence** platform that automates the extraction, transformation, 
storage, and visualization of official Indian economic indicators from authenticated 
Government of India data sources using scalable ETL pipelines.

## ⭐⭐ Project Highlights

- ✔ Government Data APIs
- ✔ Modular ETL Pipelines
- ✔ MySQL Data Warehouse
- ✔ Power BI Analytics
- ✔ Scalable Architecture

## 📖 Overview

The **India Economic Intelligence Platform** is an end-to-end ETL and Business Intelligence project developed to collect, 
process, and analyze official Indian economic indicators from multiple government data sources.

The platform follows a modular architecture that separates data sources, ETL pipelines, database operations, 
and analytics, making it scalable and easy to maintain.

Currently, the platform supports:

- Wholesale Price Index (WPI)
- Consumer Price Index (CPI)

Processed data is stored in a structured MySQL database, enabling advanced SQL analytics and interactive
Power BI dashboards for economic insights.


## ✨ Features

- Modular ETL architecture
- Government API integration
- Schema validation
- Multiple Official government data source integration
- Automated data extraction
- Data validation and transformation using Pandas
- MySQL data warehouse
- Incremental data loading
- Centralized logging
- Configuration using environment variables
- Power BI dashboards
- Clean and scalable project structure
- Easily extensible for additional economic datasets


## 🏗️ Project Architecture

```text
                   Government Data Sources
              ┌────────────────────────────────┐
              │  data.gov.in                   │
              │        └── WPI                 │
              │  eSankhyiki                    │
              │       ├── CPI                  │
              │       └── IIP                  │
              └───────────────┬────────────────┘
                              │
                     Source Connectors
                              │
                    ┌─────────▼─────────┐
                    │     sources/      │
                    └─────────┬─────────┘
                              │
                      ETL Processing Layer
                              │
          ┌───────────────────┴──────────────────┐
          │                   │                  │
      WPI Pipeline      IIP Pipeline         CPI Pipeline
          │                                      │
          └───────────────────┬──────────────────┘
                              │
                        MySQL Database
                              │
                        Power BI Dashboard
```

##  📂 Folder Structure

```text
India-Economic-Intelligence-Platform/
│
├── assets/
│   ├── diagrams/
│   └── screenshots/
│
├── config/
├── dashboard/
├── data/
├── database/
├── docs/
├── etl/
    ├── wpi/
        ├── extract.py
        ├── transform.py
        └── load.py
    ├── cpi/
        ├── extract.py
        ├── transform.py
        └── load.py
    ├── iip/
        ├── extract.py
        ├── transform.py
        └── load.py
│
├── logs/
├── notebooks/
├── scripts/
├── sources/
│   ├── datagov/
│   └── esankhyiki/
│
├── tests/
│
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## 🛠️ Technologies Used

| Category             | Technology |
|----------------------|-|
| Programming Language | Python 3.12 |
| Data Processing      | Pandas |
| Database             | MySQL |
| Data Visualization   | Power BI |
| Government APIs      | data.gov.in, eSankhyiki |
| Version Control      | Git & GitHub |
| Configuration        | python-dotenv |
| Logging              |(Python Standard Library)|


## 📊 Data Sources

### Wholesale Price Index (WPI)

- **Source:** data.gov.in
- **Provider:** Office of the Economic Adviser, Ministry of Commerce & Industry
- **Method:** REST API
- **Purpose:** Provides consumer price indices across states, sectors, divisions, 
    groups, classes, and items.

---

### Consumer Price Index (CPI)

- **Source:** eSankhyiki
- **Provider:** Ministry of Statistics and Programme Implementation (MoSPI)
- **Method:** Official Python package
- **Purpose:** Analyze consumer inflation across states, sectors, divisions, groups,
    classes, and items.

---

### Index of Industrial Production (IIP)
- **Source:**  eSankhyiki
- **Provider:**  Ministry of Statistics and Programme Implementation,  Ministry of Commerce and Industry.
- **Method:** REST API
- **Purpose:**
- 