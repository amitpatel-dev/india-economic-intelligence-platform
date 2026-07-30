# API Documentation

## Overview

The platform integrates official Government of India data sources.

---

## data.gov.in

Purpose

Provides Wholesale Price Index data.

Authentication

API Key

Implementation

sources/datagov/

Workflow

client.py
↓

endpoints.py
↓

wpi.py

↓

ETL

---

## eSankhyiki

Purpose

Provides Consumer Price Index.

Authentication

Official Python package

Implementation

sources/esankhyiki/cpi.py

Workflow

fetch_cpi_data()

↓

Monthly Loop

↓

DataFrame

↓

ETL