# Database Schema

## Overview

The project stores processed economic indicators in MySQL fact tables.

---

# fact_wpi

Purpose:

Stores Wholesale Price Index data.

Columns

| Column | Type | Description |
|---------|------|-------------|
| commodity | VARCHAR | Commodity Name |
| month | VARCHAR | Month |
| year | INT | Year |
| wpi | FLOAT | Wholesale Price Index |
| ... |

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