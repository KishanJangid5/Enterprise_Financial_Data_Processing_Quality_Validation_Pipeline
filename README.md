# Enterprise Financial Data Processing & Quality Validation Pipeline

A simulated financial data processing pipeline built using **Python, PostgreSQL, and SQL** to demonstrate data ingestion, transformation, validation, reconciliation, and structured data delivery.

## Project Overview

This project simulates a financial data services workflow in which invoice, vendor, and purchase order datasets are collected from CSV files, loaded into PostgreSQL, transformed using SQL, and validated against business rules.

The pipeline identifies duplicate invoices, missing values, invalid vendor and purchase order references, and invoice-to-PO amount discrepancies. Based on validation results, records are classified into accepted, rejected, and review categories.

The project demonstrates practical data engineering and data quality concepts relevant to enterprise financial data processing.

> **Note:** This is an independent learning project using synthetic sample data. It does not represent PRGX's actual internal systems, processes, or technology architecture.

## Project Objectives

- Generate and process sample financial datasets.
- Ingest CSV files into PostgreSQL raw tables.
- Transform data using SQL joins and views.
- Identify and classify data quality exceptions.
- Reconcile invoice amounts against purchase orders.
- Separate accepted, rejected, and review records.
- Generate structured CSV delivery files and a delivery manifest.
- Automate database operations using Python.

## Technology Stack

| Technology    | Purpose                                             |
| ------------- | --------------------------------------------------- |
| Python 3      | Data processing and automation                      |
| PostgreSQL    | Relational database and data storage                |
| SQL           | Data transformation, validation, and reconciliation |
| pgAdmin 4     | Database management and SQL execution               |
| psycopg2      | Python–PostgreSQL connectivity                      |
| python-dotenv | Secure database configuration                       |
| Git           | Version control                                     |
| GitHub        | Project hosting and documentation                   |
| VS Code       | Development environment                             |

## Project Workflow

The pipeline follows five major stages:

1. **Data Collection:** Generate synthetic invoice, vendor, and purchase order CSV files.
2. **Data Ingestion:** Load source CSV files into PostgreSQL raw tables.
3. **Data Transformation:** Join financial datasets, enrich invoice records, and calculate amount differences.
4. **Data Quality Validation:** Identify duplicates, missing values, invalid references, and amount discrepancies.
5. **Data Delivery:** Classify records and export accepted, rejected, review, and reconciliation reports.

## Data Quality Checks

The project implements the following validation rules:

| Validation                | Description                                          |
| ------------------------- | ---------------------------------------------------- |
| Duplicate detection       | Identifies repeated invoice IDs                      |
| Missing value validation  | Detects invoices with missing amounts                |
| Vendor validation         | Identifies invoices referencing unknown vendors      |
| Purchase order validation | Identifies invalid purchase order references         |
| Amount variance           | Compares invoice amounts with purchase order amounts |
| Record classification     | Assigns accepted, rejected, or review status         |

## Project Results

The sample dataset contains 8 invoice records, 4 vendor records, and 4 purchase order records.

| Delivery Category  | Records |
| ------------------ | ------: |
| Accepted invoices  |       3 |
| Rejected invoices  |       3 |
| Review invoices    |       2 |
| **Total invoices** |   **8** |

The project also generates a purchase order reconciliation report containing 4 purchase orders.

## Project Structure

```text
PRGX_Data_Services/
│
├── .gitignore
├── .env
├── README.md
│
├── data/
│   ├── raw/
│   │   ├── invoices.csv
│   │   ├── vendors.csv
│   │   └── purchase_orders.csv
│   │
│   ├── processed/
│   ├── rejected/
│   │
│   └── delivery/
│       ├── accepted_invoices.csv
│       ├── rejected_invoices.csv
│       ├── review_invoices.csv
│       ├── po_reconciliation.csv
│       └── delivery_manifest.csv
│
├── python/
│   ├── generate_sample_data.py
│   ├── create_delivery_manifest.py
│   ├── db_connection.py
│   └── check_table_counts.py
│
├── sql/
├── dbt_project/
├── logs/
└── tests/
```

## Current Implementation

- [x] Sample financial dataset generation
- [x] PostgreSQL database setup
- [x] Raw table creation and CSV ingestion
- [x] SQL joins and enriched invoice view
- [x] Data quality exception detection
- [x] Invoice classification
- [x] Purchase order reconciliation
- [x] Accepted, rejected, and review delivery views
- [x] CSV delivery exports
- [x] Delivery manifest generation
- [x] Python–PostgreSQL connection
- [x] Automated database table-count checks
- [x] Git and GitHub integration

## Future Enhancements

- [ ] Automate CSV ingestion using Python
- [ ] Automate SQL transformation execution
- [ ] Automate data quality validation
- [ ] Build an end-to-end pipeline execution script
- [ ] Integrate DBT for modular transformations and testing
- [ ] Integrate Prefect for workflow orchestration
- [ ] Add structured logging and error handling
- [ ] Implement automated testing
- [ ] Improve pipeline monitoring and reporting

## Learning Outcomes

Through this project, I am developing practical skills in:

- Financial data processing and reconciliation
- Relational database management
- SQL joins, CTEs, window functions, and views
- Data quality validation and exception handling
- Python database connectivity and automation
- Structured data delivery
- Git-based version control and GitHub collaboration

## Author

**Kishan Jangid**

GitHub: [KishanJangid5](https://github.com/KishanJangid5)

---

*This project is developed for educational and portfolio purposes using synthetic financial data.*
