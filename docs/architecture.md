# Project Architecture

## Overview

The India Economic Intelligence Platform follows a modular ETL architecture that separates source connectors, 
ETL pipelines, database operations, and analytics into independent components.

## Architecture Diagram

[Architecture Image]

## Directory Structure

- config/
- database/
- sources/
- etl/
- dashboard/
- docs/

## Source Layer

### data.gov.in

Responsible for connecting to the Government of India Data Portal.

Modules:

- endpoints.py
- auth.py (or client.py)
- exceptions.py
- wpi.py
# Not in current version.

### eSankhyiki

Responsible for retrieving  data.

Modules:

- cpi.py
- wpi.py
- iip.py
- nas.py
- rbi.py

## ETL Layer

Each dataset has an independent ETL pipeline.
    Extract
      ↓
    Transform
      ↓
    Load

### Current pipeline areas include:

etl/
├── cpi/
├── iip/
├── nas/
├── rbi/
└── wpi/

Extract → Transform → Load
### The RBI layer is further divided into dataset-specific pipelines.
etl/rbi/
├── bop_component/
├── bop_india/
├── foreign_trade/
├── forex_reserve/
└── trade/

## Configuration
Location - config/

The configuration layer stores reusable project configuration.
Examples include:
config/
  ├── schemas.py
  └── rbi_indicators.py

## Database Layer
Location - Database/

Responsible for:

- Database connection
- Table creation
- Schema management

## Dashboard Layer

Power BI dashboards consume data directly from MySQL.

## Scalability

New datasets can be added by creating:

- source connector
- ETL pipeline
- database schema
- Idempotent loading
- Pagination

### Logging

The platform uses Python's standard logging framework.

Logging is used for:

 ● Pipeline start/end
 ● Extraction progress
 ● API errors
 ● Empty responses
 ● Transformation results
 ● Database loading
 ● Exceptions

Production ETL modules avoid ad-hoc print() statements and use centralized logging instead.
