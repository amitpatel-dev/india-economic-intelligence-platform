
# 📈 🇮🇳 India Economic Intelligence Platform

![Project](https://img.shields.io/badge/Project-India%20Economic%20Intelligence%20Platform-0A66C2)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)
![ETL](https://img.shields.io/badge/Architecture-ETL-blue)
![Status](https://img.shields.io/badge/Status-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)


## 📑 Overview

> Click any section below to navigate directly to its information.

| Section                                                      | Description                                         |
|--------------------------------------------------------------|-----------------------------------------------------|
| [📝 Project Description](#-project-description)              | What it represents                                  |
| [🎯 Project Objectives](#-project-objectives)                | Purpose and goals of the platform                   |
| [🏗️ Architecture](#️-architecture)                          | Current end-to-end system architecture              |
| [📊 Data Pipelines](#-data-pipelines)                        | Economic datasets integrated into the platform      |
| [🔌 Data Sources](#-data-sources)                            | Official government data sources and connectors     |
| [⚙️ ETL Workflow](#️-etl-workflow)                           | Extraction, transformation, validation, and loading |
| [🧹 Data Quality & Validation](#-data-quality--validation)   | Data-quality and integrity controls                 |
| [🗄️ Database Architecture](#️-database-architecture)        | MySQL storage architecture                          |
| [📁 Project Structure](#-project-structure)                  | Repository organization                             |
| [🛠️ Technologies](#️-technologies)                          | Technology stack                                    |
| [📈 Current Dataset Status](#-current-dataset-status)        | Completed pipeline results                          |
| [🚀 Setup & Installation](#-setup--installation)             | Local setup                                         |
| [▶️ Running the Platform](#️-running-the-platform)           | Running the ETL platform                            |
| [🔐 Configuration](#-configuration)                          | Environment and credentials                         |
| [📊 Analytics & BI](#-analytics--bi)                         | SQL and Power BI layer                              |
| [🔄 Idempotency & Reliability](#-idempotency--reliability)   | Duplicate prevention and reliability                |
| [🧭 Future Enhancements](#-future-enhancements)              | Planned improvements                                |
| [👤 Author](#-author)                                        | Project information                                 |

---

## 📝 Project Description

A modular **Data Engineering** and **Business Intelligence** platform that automates the extraction, transformation, 
storage, and visualization of official Indian economic indicators from authenticated 
Government of India data sources using scalable ETL pipelines.

## 🎯 Project Objectives

The **India Economic Intelligence Platform** is designed to build a centralized and extensible data platform for official Indian economic statistics.

The primary objectives are:

- Integrate official Indian economic datasets through reusable source connectors.
- Automate data extraction through modular ETL pipelines.
- Handle API pagination and large-volume datasets.
- Standardize heterogeneous government data.
- Perform data cleaning and validation using Python and Pandas.
- Detect duplicate observations before database loading.
- Generate deterministic record keys for idempotent processing.
- Store processed data in structured MySQL fact tables.
- Provide a reliable foundation for SQL analytics and Power BI.
- Make it easy to add additional economic datasets in the future.

---

## 🏗️ Architecture

The platform follows a modular layered architecture.

```text
                    OFFICIAL GOVERNMENT DATA
                              │
              ┌───────────────┴───────────────┐
              │                               │
         eSankhyiki / MoSPI              RBI Data
              │                               │
              └───────────────┬───────────────┘
                              │
                              ▼
                    SOURCE CONNECTORS
                              │
              ┌───────────────┴──────────────┐
              │                              │
       sources/esankhyiki/             RBI source layer
              │                              │
       ┌──────┼──────┬──────┐                │
       │      │      │      │                │
      CPI    IIP    NAS    WPI              RBI
       │      │      │      │                │
       └─────────┬──────────┘ ┌──────────────┼──────────────┐
                 │            │              │              │
                 │        Trade / FT        BOP       Forex Reserve
                 │            │              │              │
                 │            └──────────────┴──────────────┘
                 │                           │
                 │                           ▼
                 │            ┌─────────────────────────┐
                 │            │      ETL PROCESSING     │
                 │            │                         │
                 └────────────│ Extract                 │
                              │    ↓                    │
                              │ Transform               │
                              │    ↓                    │
                              │ Validate                │
                              │    ↓                    │
                              │ Load                    │
                              └────────────┬────────────┘
                                           │
                                           ▼
                              ┌─────────────────────────┐
                              │         MySQL           │
                              │                         │
                              │ Economic Fact Tables    │
                              │ Constraints             │
                              │ Indexes                 │
                              │ Record Keys             │
                              └────────────┬────────────┘
                                           │
                                           ▼
                              ┌─────────────────────────┐
                              │     ANALYTICS LAYER     │
                              │                         │
                              │ SQL Analytics           │
                              │ Power BI                │
                              │ Economic Intelligence   │
                              └─────────────────────────┘

📝 Architecture Principles

The platform is designed around:

  ●  Separation of concerns
  ●  Reusable source connectors
  ●  Modular ETL pipelines
  ●  Schema-driven database design
  ●  Idempotent data loading
  ●  Centralized logging
  ●  Scalability for large datasets
  ●  Extensibility for future economic indicators


📊 Data Pipelines

The platform currently contains the following ETL pipelines:

Dataset             Domain	                        Status
WPI               	Wholesale Price Index	        ✅ Completed
CPI	                Consumer Price Index	        ✅ Completed
IIP	                Index of Industrial Production	✅ Completed
NAS	                National Accounts Statistics	✅ Completed
RBI Foreign Trade	Foreign Trade	                ✅ Completed
RBI BOP	            Balance of Payments	            ✅ Completed
RBI Forex Reserve	Foreign Exchange Reserves	    ✅ Completed

🔌 Data Sources
eSankhyiki

The current implementation uses the eSankhyiki ecosystem for the following economic datasets:
👇
 ➤ WPI
 ➤ CPI
 ➤ IIP
 ➤ NAS
 ➤ RBI-related datasets supported through the project's source layer

⭐⭐Current source connector structure:

sources/
└── esankhyiki/
    ├── cpi.py
    ├── iip.py
    ├── nas.py
    ├── rbi.py
    └── wpi.py
    
✏️ Important Architecture Change

The project initially used data.gov.in for WPI during early development.

The current implementation has migrated WPI to eSankhyiki.

Therefore, data.gov.in is not part of the current WPI architecture.

⚙️ ETL Workflow

Each dataset follows the general ETL pattern:

Government API
      │
      ▼
   Extract
      │
      ▼
   Transform
      │
      ├── Cleaning
      ├── Type conversion
      ├── Missing-value handling
      ├── Validation
      ├── Duplicate detection
      └── Record-key generation
      │
      ▼
    Schema
      │
      ▼
     Load
      │
      ▼
    MySQL

1. Extract

The extraction layer is responsible for:

 ● Connecting to official APIs.
 ● Applying API filters.
 ● Handling pagination.
 ● Combining API pages.
 ● Handling empty responses.
 ● Managing source-specific parameters.
 ● Logging extraction progress and errors.

2. Transform

The transformation layer:

 ● Standardizes column names.
 ● Converts data types.
 ● Handles missing values.
 ● Validates required fields.
 ● Converts numeric measures.
 ● Detects duplicate business records.
 ● Creates deterministic record keys.

3. Schema

The schema layer creates and maintains the corresponding MySQL fact tables.

It defines:

 ● Columns
 ● Data types
 ● Primary keys
 ● Unique constraints
 ● Indexes
 ● Nullable dimensions

4. Load

The loading layer:

 ● Validates transformed data.
 ● Inserts records into MySQL.
 ● Uses unique constraints for idempotency.
 ● Processes large datasets in batches.
 ● Commits successful transactions.
 ● Handles database errors and rollback.

🧹 Data Quality & Validation

Data quality is incorporated directly into the ETL pipelines.

Validation controls

The platform performs:

 ● Required-column validation
 ● Data-type validation
 ● Numeric-value validation
 ● Missing-value handling
 ● Duplicate detection
 ● Record-key uniqueness checks
 ● API-response validation
 ● Empty-response handling
 ● Database-level uniqueness enforcement

🗄️ Database Architecture

MySQL is used as the centralized storage layer.

The project follows a fact-oriented design where each economic dataset is stored in a dedicated fact table.

Examples:

 ✦︎ fact_cpi
 ✦︎ fact_nas
 ✦︎ fact_wpi
 ✦︎ fact_rbi_foreign_trade
 ✦︎ fact_rbi_bop
 ✦︎ fact_rbi_forex_reserve

📌 Database design principles

The database uses:

 ● PRIMARY KEY for row identification.
 ● UNIQUE KEY for idempotency.
 ● Secondary indexes for frequently queried dimensions.
 ● DECIMAL types for economic measures.
 ● Nullable columns for optional source dimensions.
 ● TIMESTAMP fields for record creation.

The detailed table definitions are maintained in:
📁 Database

📁 Project Structure

India-Economic-Intelligence-Platform/
│
├── assets/
│   ├── diagrams/
│   └── screenshots/
│
├── config/
│
├── dashboard/
│
├── data/
│   ├── archive/
│   ├── processed_data/
│   └── raw_data/
│
├── database/
│
├── docs/
│
├── etl/
│   ├── cpi/
│   │   ├── extract.py
│   │   ├── transform.py
│   │   ├── schema.py
│   │   └── load.py
│   │
│   ├── iip/
│   │   ├── extract.py
│   │   ├── transform.py
│   │   └── load.py
│   │
│   ├── nas/
│   │   ├── extract.py
│   │   ├── transform.py
│   │   └── load.py
│   │
│   ├── rbi/
│   │   ├── bop_component/
│   │   ├── bop_india/
│   │   ├── foreign_trade/
│   │   ├── forex_reserve/
│   │   ├── trade/
│   │   └── extract.py
│   │
│   └── wpi/
│       ├── extract.py
│       ├── transform.py
│       └── load.py
│
├── notebooks/
│
├── scripts/
│
├── sources/
│   ├── datagov/
│   └── esankhyiki/
│       ├── cpi.py
│       ├── iip.py
│       ├── nas.py
│       ├── rbi.py
│       └── wpi.py
│
├── tests/
│
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt

👇 Runtime files excluded from Git

The repository intentionally excludes:

 ✦ .venv/
 ✦ .idea/
 ✦ __pycache__/
 ✦ *.pyc
 ✦ .env
 ✦ logs/
 ✦ .ipynb_checkpoints/
 ✦ *.pbix


## 🛠️ Technologies Used

    Category                                Technology
🛠️ Programming Language                     Python 3.12
📊 Data Processing                          Pandas
🗄️ Database                                  MySQL
📈 Business Intelligence                    Power BI
🏛️ Government Data                          eSankhyiki / MoSPI, RBI
🔌 API Integration                          eSankhyiki and Python API clients
🌿 Version Control                          Git & GitHub
⚙️ Configuration                            python-dotenv
📝 Logging                                  Python logging
🔗 Database Connectivity                    MySQL Connector


📈 Current Dataset Status

The ETL development phase has been completed for the current datasets.

Pipeline	                            Status	
➡ WPI	                                    ✅ Complete	
➡ CPI	                                    ✅ Complete	
➡ IIP	                                    ✅ Complete	
➡ NAS	                                    ✅ Complete	
➡ RBI Foreign Trade	                    ✅ Complete	
➡ RBI BOP	                                ✅ Complete	
➡ RBI Forex Reserve	                    ✅ Complete


🔄 Idempotency & Reliability

Idempotency is implemented to make repeated pipeline execution safe.

Each transformed observation receives a deterministic SHA-256 record_key.


💾 Large Dataset Handling

The CPI dataset demonstrated the need for scalable extraction and loading.

The pipeline uses:

API pagination 

🔐 Configuration

Sensitive configuration values are stored outside the source code.

Create a local:

🔹 .env

using:

🔹 .env.example

Never commit:

🔹 .env

The project .gitignore also excludes environment-specific and runtime-generated files.

🚀 Setup

Detailed installation and configuration instructions are maintained separately 
so that the README remains focused on the architecture and project itself.

📘 **Complete Setup Guide**

👉Follow the step-by-step **[Setup Guide](docs/setup_guide.md)** to configure the Python environment, 
dependencies, MySQL database, environment variables, API access, and run the ETL pipelines

The setup guide covers:

🔴 Repository setup

🔴 Python virtual environment

🔴 Dependency installation

🔴 Environment variables

🔴 MySQL configuration

🔴 API configuration

🔴 Running the platform


📌 Project Status
ETL Layer

Completed ✅

The current ETL platform successfully integrates:

✔ WPI
✔ CPI
✔ IIP
✔ NAS
✔ RBI Foreign Trade
✔ RBI BOP
✔ RBI Forex Reserve 

🧭 Future Enhancements

Planned improvements include:

 ● Incremental extraction based on previously loaded periods.
 ● Automated scheduled ETL execution.
 ● Expanded economic datasets.
 ● Automated data-quality monitoring.
 ● Data lineage and metadata management.
 ● Comprehensive automated unit and integration tests.
 ● Dimensional/star-schema analytical layer.
 ● Advanced SQL economic indicators.
 ● Expanded Power BI dashboards.
 ● Pipeline monitoring and alerting.
 ● Production deployment and orchestration.

👤 Author

Amit Patel

Data Analytics & Data Engineering Portfolio Project

⭐⭐ Project Summary

The India Economic Intelligence Platform demonstrates an end-to-end approach to building a modular economic data platform using official government data sources.

The platform combines:

Government APIs → Python ETL → Data Validation → MySQL → SQL Analytics → Power BI

with a focus on:

🔺 Data engineering
🔺 ETL automation
🔺 Data quality
🔺 Database design
🔺 Idempotent processing

🔨 Next Update:
 ● Advanced SQL analytics
 ● Exploratory Data Analysis (EDA)
 ● Power BI dashboards