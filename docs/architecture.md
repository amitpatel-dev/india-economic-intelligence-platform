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

### eSankhyiki

Responsible for retrieving CPI data.

Modules:

- cpi.py

## ETL Layer

Each dataset has an independent ETL pipeline.

### WPI

Extract → Transform → Load

### CPI

Extract → Transform → Load

## Database Layer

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