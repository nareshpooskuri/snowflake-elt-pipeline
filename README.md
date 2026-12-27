# Snowflake ELT Pipeline with SnowPipe

> Portfolio project by Naresh Pooskuri, Data Engineer. Built with sample data to demonstrate production-style data engineering patterns.

## Problem

Customer files land continuously and contain updated records for existing customers; the curated table must always hold the latest version without duplicates.

## Solution

SnowPipe auto-ingests files into a raw table, then an ELT transform deduplicates to the latest record per customer and `MERGE`s into the curated table. A Python validator checks files before load.

## Architecture

```mermaid
flowchart LR
    A[Customer CSV] --> B[Stage]
    B --> C[SnowPipe]
    C --> D[RAW.CUSTOMERS_RAW]
    D --> E[MERGE transform]
    E --> F[CURATED.CUSTOMERS]
```

## Tech Stack

Snowflake, SnowSQL, SnowPipe, SQL, Python

## How to Run

```bash
python src/validate.py data/customers.csv
pytest
snowsql -f sql/01_setup.sql
snowsql -f sql/02_pipe.sql
snowsql -f sql/03_transform.sql
```

## Sample Output

```text
customer_id  name         email                    country
101          Alice Smith  alice.smith@example.com  US
102          Bob Jones    bob@example.com          CA
103          Carol Lee    carol@example.com        GB
```

## Author

Naresh Pooskuri — Data Engineer

- GitHub: https://github.com/nareshpooskuri
- LinkedIn: https://linkedin.com/in/naresh-pooskuri-202357200
