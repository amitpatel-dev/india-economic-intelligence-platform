# Database Schema

## Overview

The project stores processed economic indicators in MySQL fact tables.

---

# fact_wpi

## Purpose

Stores processed **Wholesale Price Index (WPI)** observations.

## Columns

| Column | Type | Description |
|---|---|---|
| `base_year` | VARCHAR | WPI base year |
| `series` | VARCHAR | WPI series |
| `year` | INT | Observation year |
| `month` | VARCHAR | Observation month |
| `state` | VARCHAR | State |
| `sector` | VARCHAR | Sector |
| `division` | VARCHAR | WPI Division |
| `group` | VARCHAR | WPI Group |
| `item` | VARCHAR | WPI Item |
| `wpi_index` | FLOAT | WPI Index |
| `inflation` | FLOAT | Inflation Rate |

---

# fact_cpi

Purpose:

Stores Consumer Price Index data.

Columns

| Column | Type | Description |
|---------|------|-------------|
| state | VARCHAR | State |
| sector | VARCHAR | Rural/Urban |
| division | VARCHAR | CPI Division |
| group | VARCHAR | CPI Group |
| class | VARCHAR | CPI Class |
| item | VARCHAR | CPI Item |
| cpi_index | FLOAT | CPI Index |
| inflation | FLOAT | Inflation Rate |

---


# fact_iip

## Purpose

Stores processed **Index of Industrial Production (IIP)** observations.

## Columns

| Column | Type | Description |
|---|---|---|
| `base_year` | VARCHAR | IIP base year |
| `series` | VARCHAR | IIP series |
| `year` | INT | Observation year |
| `month` | VARCHAR | Observation month |
| `sector` | VARCHAR | Industrial sector |
| `division` | VARCHAR | IIP Division |
| `group` | VARCHAR | IIP Group |
| `item` | VARCHAR | IIP Item |
| `iip_index` | FLOAT | IIP Index |
| `growth_rate` | FLOAT | Growth Rate |

---

# fact_nas

## Purpose

Stores processed **National Accounts Statistics (NAS)** observations.

## Columns

| Column | Type | Description |
|---|---|---|
| `indicator_code` | INT | NAS indicator code |
| `indicator` | VARCHAR | NAS indicator |
| `base_year` | VARCHAR | NAS base year |
| `series` | VARCHAR | NAS series |
| `year` | VARCHAR | Financial year |
| `frequency` | VARCHAR | Annual / Quarterly |
| `revision` | VARCHAR | Revision |
| `industry` | VARCHAR | Industry |
| `subindustry` | VARCHAR | Sub-industry |
| `institutional_sector` | VARCHAR | Institutional sector |
| `quarter` | VARCHAR | Quarter |
| `current_price` | DECIMAL | Current-price value |
| `constant_price` | DECIMAL | Constant-price value |
| `unit` | VARCHAR | Measurement unit |
| `record_key` | CHAR(64) | Unique record identifier |

---

# fact_rbi_trade

## Purpose

Stores processed **RBI trade** observations.

## Columns

| Column | Type | Description |
|---|---|---|
| `...` | `...` | ... |

---
# fact_rbi_foreign_trade

## Purpose

Stores processed **RBI foreign trade** observations.

## Columns

| Column | Type | Description |
|---|---|---|
| `...` | `...` | ... |

---
# fact_rbi_foreign_trade

## Purpose

Stores processed **RBI foreign trade** observations.

## Columns

| Column | Type | Description |
|---|---|---|
| `...` | `...` | ... |

---
# fact_rbi_bop_india

## Purpose

Stores processed **RBI Balance of Payments** observations.

## Columns

| Column | Type | Description |
|---|---|---|
| `...` | `...` | ... |

---
# fact_rbi_bop_component

## Purpose

Stores processed **RBI Balance of Payments component** observations.

## Columns

| Column | Type | Description |
|---|---|---|
| `...` | `...` | ... |

---

# fact_rbi_forex_reserve

## Purpose

Stores processed **RBI foreign exchange reserve** observations.

## Columns

| Column | Type | Description |
|---|---|---|
| `...` | `...` | ... |

---