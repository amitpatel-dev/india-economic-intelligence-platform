# Setup Guide

## Prerequisites

- Python 3.12
- MySQL 8+
- Git
- Power BI Desktop

## Clone Repository

```bash
git clone ...
```

## Create Virtual Environment

```bash
python -m venv .venv
```

## Activate

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

```bash
source .venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Configure Environment

Create

.env

Example

DB_HOST=

DB_USER=

...

## Create Database

```sql
CREATE DATABASE india_economic_db;
```

## Run ETL

```bash
python main.py
```

Expected output

- WPI extracted
- CPI extracted
- Tables created
- Data loaded