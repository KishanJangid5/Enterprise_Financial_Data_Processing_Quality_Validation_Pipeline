# Enterprise Financial Data Processing & Quality Validation Pipeline

**A Python, PostgreSQL, SQL, and dbt-based data processing pipeline for financial invoice validation, data quality monitoring, purchase order reconciliation, and structured delivery reporting.**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-336791)
![dbt](https://img.shields.io/badge/Transformation-dbt-orange)
![SQL](https://img.shields.io/badge/SQL-PostgreSQL-blue)
![Testing](https://img.shields.io/badge/Tests-Passing-brightgreen)
![Git](https://img.shields.io/badge/Version_Control-Git-orange)

---

## 1. Project Overview

The **Enterprise Financial Data Processing & Quality Validation Pipeline** is an end-to-end data engineering project designed to demonstrate how financial transaction data can be ingested, validated, transformed, reconciled, tested, and prepared for downstream delivery.

The project uses synthetic invoice, vendor, and purchase order datasets to simulate common financial data processing scenarios.

The pipeline identifies data quality issues such as:

- Duplicate invoices
- Missing invoice amounts
- Invalid vendor references
- Invalid purchase order references
- Invoice and purchase order amount variances
- Potential purchase order overbilling

It then classifies invoice records, reconciles purchase orders against invoice totals, runs automated data quality tests, and generates structured CSV delivery files.

The solution combines Python automation, PostgreSQL database processing, SQL transformations, dbt modeling, automated testing, and Git-based version control.

**Important:** This is an independently developed portfolio project using synthetic data. It is not PRGX's internal software, proprietary workflow, or actual production implementation.

---

## 2. Project Objectives

The main objectives are to:

1. Generate and process structured financial sample data.
2. Load raw CSV datasets into PostgreSQL.
3. Build SQL-based data transformation and validation logic.
4. Identify and categorize financial data quality exceptions.
5. Classify invoices into Accepted, Rejected, and Review categories.
6. Reconcile invoice amounts against purchase order values.
7. Implement a modular transformation architecture using dbt.
8. Create automated schema and business-rule tests.
9. Automate the complete pipeline using Python.
10. Generate standardized delivery files and a delivery manifest.
11. Maintain logs and handle pipeline execution failures.
12. Validate the solution through automated integration tests.

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Data ingestion, automation, validation, exports, logging |
| PostgreSQL 19 | Relational database and data storage |
| SQL | Data transformation, classification, validation, reconciliation |
| dbt Core | Modular data transformation and testing |
| dbt-postgres | PostgreSQL adapter for dbt |
| psycopg2 | Python-to-PostgreSQL connectivity |
| python-dotenv | Environment variable management |
| CSV | Source datasets and delivery outputs |
| Git | Version control |
| GitHub | Project repository and source code hosting |
| VS Code | Development environment |
| pgAdmin 4 | PostgreSQL database administration |

---

## 4. Project Architecture

The pipeline follows a structured data processing workflow.

```text
                  SYNTHETIC SOURCE DATA
                           |
             +-------------+-------------+
             |             |             |
          Invoices       Vendors     Purchase Orders
          CSV File      CSV File        CSV File
             |             |             |
             +-------------+-------------+
                           |
                           v
                  PYTHON DATA INGESTION
                           |
                           v
                    POSTGRESQL
                       RAW LAYER
                           |
               +-----------+-----------+
               |                       |
               v                       v
          SQL TRANSFORMATIONS      DBT TRANSFORMATIONS
               |                       |
               v                       v
          SQL VALIDATION          STAGING MODELS
               |                       |
               v                       v
        DATA QUALITY REPORT     INTERMEDIATE MODELS
                                       |
                                       v
                                  MART MODELS
                                       |
                                       v
                                 DBT TESTS
                                       |
                                       v
                            INVOICE CLASSIFICATION
                                       |
                                       v
                            PO RECONCILIATION
                                       |
                                       v
                            PYTHON DELIVERY EXPORTS
                                       |
                                       v
                              DELIVERY MANIFEST
                                       |
                                       v
                              FINAL CSV FILES
```

The Python orchestrator executes the complete workflow and records pipeline execution events in a log file.

---

## 5. Repository Structure

```text
Enterprise_Financial_Data_Processing_Quality_Validation_Pipeline/
│
├── .env
├── .gitignore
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
│   ├── db_connection.py
│   ├── check_table_counts.py
│   ├── load_csv_to_postgres.py
│   ├── run_sql_pipeline.py
│   ├── validate_data_quality.py
│   ├── export_delivery_files.py
│   ├── create_delivery_manifest.py
│   ├── pipeline_logger.py
│   └── run_pipeline.py
│
├── sql/
│   ├── 01_create_enriched_view.sql
│   ├── 02_create_data_quality_exceptions.sql
│   ├── 03_create_invoice_classification.sql
│   ├── 04_create_po_reconciliation.sql
│   └── 05_create_delivery_views.sql
│
├── financial_data_dbt/
│   ├── dbt_project.yml
│   ├── models/
│   │   ├── staging/
│   │   │   ├── sources.yml
│   │   │   ├── stg_invoices.sql
│   │   │   ├── stg_vendors.sql
│   │   │   └── stg_purchase_orders.sql
│   │   │
│   │   ├── intermediate/
│   │   │   ├── int_invoice_enriched.sql
│   │   │   └── int_data_quality_exceptions.sql
│   │   │
│   │   └── marts/
│   │       ├── mart_invoice_classified.sql
│   │       ├── mart_po_reconciliation.sql
│   │       └── schema.yml
│   │
│   └── tests/
│       ├── assert_invoice_status_matches_issue.sql
│       └── assert_po_reconciliation_math.sql
│
├── tests/
│   └── test_pipeline.py
│
└── logs/
    └── pipeline.log
```

**Note:** `.env`, `.venv`, generated dbt artifacts, and log files are excluded from Git using `.gitignore`. The `.env` file is created locally and is not part of the published repository.

---

## 6. Sample Dataset

The project uses three synthetic source datasets.

### Invoices

Contains invoice transaction information.

| Column | Description |
|---|---|
| invoice_id | Invoice identifier |
| vendor_id | Vendor reference |
| po_id | Purchase order reference |
| invoice_date | Invoice transaction date |
| amount | Invoice amount |

### Vendors

Contains vendor master information.

| Column | Description |
|---|---|
| vendor_id | Vendor identifier |
| vendor_name | Vendor name |
| country | Vendor country |

### Purchase Orders

Contains purchase order information.

| Column | Description |
|---|---|
| po_id | Purchase order identifier |
| vendor_id | Vendor reference |
| po_amount | Approved purchase order amount |

### Sample data characteristics

The synthetic dataset contains:

- 8 invoice records
- 4 vendor records
- 4 purchase order records

It intentionally includes duplicate records, missing values, invalid references, and amount discrepancies to demonstrate validation and exception handling.

---

## 7. Data Quality Validation

The pipeline implements multiple financial data quality checks.

| Validation rule | Description |
|---|---|
| Duplicate Invoice | Identifies repeated invoice identifiers |
| Missing Amount | Identifies invoices without an amount |
| Invalid Vendor | Identifies vendor references missing from vendor master data |
| Invalid Purchase Order | Identifies purchase order references missing from purchase order data |
| Amount Variance | Identifies differences between invoice amount and purchase order amount |

### Sample validation results

| Exception type | Findings |
|---|---:|
| AMOUNT_VARIANCE | 2 |
| DUPLICATE_INVOICE | 2 |
| INVALID_PURCHASE_ORDER | 1 |
| INVALID_VENDOR | 1 |
| MISSING_AMOUNT | 1 |
| **Total findings** | **7** |

These are exception findings, not necessarily seven distinct invoices. One invoice can have multiple validation issues.

### Invoice classification

Each invoice is assigned a processing status.

| Status | Meaning |
|---|---|
| ACCEPTED | Invoice passes the implemented validation rules |
| REJECTED | Invoice contains a critical validation issue |
| REVIEW | Invoice has an amount variance requiring further investigation |

The classification logic is implemented in SQL and dbt.

Amount variances are classified for review rather than automatically rejected.

---

## 8. Purchase Order Reconciliation

The reconciliation process compares purchase order amounts with the total invoice amounts associated with each purchase order.

The calculation is:

```sql
reconciliation_difference =
    total_invoiced_amount - po_amount
```

### Reconciliation statuses

| Status | Meaning |
|---|---|
| NO_INVOICES | No associated invoices |
| INCOMPLETE_DATA | Associated invoice data is incomplete |
| POTENTIAL_OVERBILLING | Total invoiced amount exceeds the PO amount |
| UNDER_BILLED | Total invoiced amount is below the PO amount |
| BALANCED | Total invoiced amount equals the PO amount |

### Sample reconciliation results

| PO ID | PO Amount | Invoiced Amount | Difference | Status |
|---|---:|---:|---:|---|
| PO101 | 50,000 | 75,000 | 25,000 | POTENTIAL_OVERBILLING |
| PO102 | 75,000 | 75,000 | 0 | BALANCED |
| PO103 | 30,000 | 32,000 | 2,000 | POTENTIAL_OVERBILLING |
| PO104 | 60,000 | 60,000 | 0 | BALANCED |

A positive difference is an investigation flag, not proof of overbilling. Purchase order amendments and applicable business rules must also be considered.

---

## 9. dbt Transformation Architecture

The project uses dbt Core with the PostgreSQL adapter to implement modular transformations.

### Staging layer

Staging models read raw PostgreSQL tables and standardize the source fields.

- `stg_invoices`
- `stg_vendors`
- `stg_purchase_orders`

### Intermediate layer

Intermediate models combine and prepare data for downstream processing.

- `int_invoice_enriched`
- `int_data_quality_exceptions`

### Mart layer

Mart models produce business-ready outputs.

- `mart_invoice_classified`
- `mart_po_reconciliation`

### dbt testing

The project includes schema tests and custom SQL business-rule tests.

Schema tests cover:

- Not-null constraints
- Accepted values
- Unique purchase order identifiers

Singular tests cover:

- Correct mapping between invoice issue types and processing statuses
- Mathematical consistency of PO reconciliation calculations

### dbt test results

**11 out of 11 data tests passed.**

---

## 10. End-to-End Pipeline Automation

The main orchestration script is:

```text
python/run_pipeline.py
```

It executes six stages in sequence.

| Stage | Description |
|---|---|
| 1. CSV Ingestion | Loads source CSV files into PostgreSQL |
| 2. SQL Transformations | Executes the five SQL transformation scripts |
| 3. Data Quality Validation | Summarizes financial data exceptions |
| 4. dbt Build and Tests | Builds dbt models and executes tests |
| 5. Delivery File Exports | Exports business-ready dbt mart records |
| 6. Delivery Manifest | Generates a manifest containing delivery file information |

The orchestrator uses Python subprocess execution and checks stage exit codes. A failed stage stops the pipeline.

The logging module records execution events, stage completion, and errors.

---

## 11. Delivery Outputs

The pipeline generates five delivery files.

| File | Purpose |
|---|---|
| accepted_invoices.csv | Invoices that passed validation |
| rejected_invoices.csv | Invoices rejected by validation rules |
| review_invoices.csv | Invoices requiring investigation |
| po_reconciliation.csv | Purchase order reconciliation results |
| delivery_manifest.csv | Delivery file names, record counts, descriptions, and generation timestamps |

### Sample delivery counts

| Output | Records |
|---|---:|
| Accepted invoices | 3 |
| Rejected invoices | 3 |
| Review invoices | 2 |
| PO reconciliation | 4 |

The delivery manifest records metadata for the four exported business files.

---

## 12. Automated Testing

The project includes Python integration tests and dbt tests.

### Python integration tests

Test file:

```text
tests/test_pipeline.py
```

The suite validates:

- Raw invoice count
- Raw vendor count
- Raw purchase order count
- Accepted invoice count
- Rejected invoice count
- Review invoice count
- Data quality exception counts
- Delivery file record counts

Execution:

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```

**Result: 16 tests passed.**

These integration tests require a working PostgreSQL connection and the pipeline's expected output files.

### dbt tests

From the dbt project directory:

```powershell
cd financial_data_dbt
dbt test
```

**Result: 11 tests passed.**

### Complete dbt build

```powershell
dbt build
```

**Result: 18 successful operations — 7 models and 11 tests.**

---

## 13. Installation and Setup

### Prerequisites

Install:

- Python 3.12
- PostgreSQL
- pgAdmin 4
- Git
- Visual Studio Code

### Step 1: Clone the repository

```powershell
git clone https://github.com/KishanJangid5/Enterprise_Financial_Data_Processing_Quality_Validation_Pipeline.git

cd Enterprise_Financial_Data_Processing_Quality_Validation_Pipeline
```

### Step 2: Create a virtual environment

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Python dependencies

```powershell
python -m pip install --upgrade pip

python -m pip install psycopg2-binary python-dotenv
```

Install dbt:

```powershell
python -m pip install "dbt-core==1.12.8" "dbt-postgres==1.11.0"
```

Verify the installation:

```powershell
dbt --version
```

### Step 4: Create the PostgreSQL database

Create a database named:

```text
prgx_data_services
```

Create the following raw tables in that database using pgAdmin Query Tool or psql:

```sql
CREATE TABLE raw_invoices (
    invoice_id VARCHAR(20),
    vendor_id VARCHAR(20),
    po_id VARCHAR(20),
    invoice_date DATE,
    amount NUMERIC(12,2)
);

CREATE TABLE raw_vendors (
    vendor_id VARCHAR(20),
    vendor_name VARCHAR(100),
    country VARCHAR(50)
);

CREATE TABLE raw_purchase_orders (
    po_id VARCHAR(20),
    vendor_id VARCHAR(20),
    po_amount NUMERIC(12,2)
);
```

The Python ingestion script loads data into these existing tables.

### Step 5: Configure database credentials

Create a `.env` file in the project root:

```text
DB_HOST=localhost
DB_NAME=prgx_data_services
DB_USER=postgres
DB_PASSWORD=your_local_postgresql_password
DB_PORT=5432
```

Replace the example password with your local PostgreSQL password.

Do not commit `.env` to GitHub.

### Step 6: Configure dbt

Create or update:

```text
%USERPROFILE%\.dbt\profiles.yml
```

Use the following profile structure:

```yaml
financial_data_dbt:
  target: dev

  outputs:
    dev:
      type: postgres
      host: localhost
      user: postgres
      password: "{{ env_var('DBT_PASSWORD') }}"
      port: 5432
      dbname: prgx_data_services
      schema: analytics
      threads: 4
```

Set the password as a PowerShell environment variable for the current terminal session:

```powershell
$env:DBT_PASSWORD = "your_local_postgresql_password"
```

Use the same local password configured for your database.

Validate the connection:

```powershell
cd financial_data_dbt

dbt debug
```

The connection checks should pass before running the pipeline.

---

## 14. Running the Complete Pipeline

Return to the repository root:

```powershell
cd ..
```

Ensure the virtual environment is active and both `.env` and dbt profile credentials are configured.

Run:

```powershell
python .\python\run_pipeline.py
```

The orchestrator executes all six stages automatically.

To run the Python integration tests:

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```

---

## 15. Important Design Considerations and Limitations

This project is a portfolio implementation using a small synthetic dataset. It demonstrates core data engineering concepts but is not intended to represent a production financial processing platform.

Some considerations for a production implementation include:

1. **Duplicate identification:** The current duplicate ranking uses invoice date. Exact ties should use a stable source row identifier or ingestion timestamp in a production system.
2. **Reconciliation scope:** Rejected invoices are excluded from PO reconciliation. Consequently, incomplete or rejected records may not contribute to the reconciliation totals.
3. **Overbilling flags:** A positive reconciliation difference is a potential issue requiring investigation, not confirmation of overbilling.
4. **Full refresh:** Raw tables are truncated and reloaded on each run. Incremental ingestion and historical tracking are not implemented.
5. **Export replacement:** Files are staged before replacement, but replacing multiple destination files is not a fully atomic multi-file transaction.
6. **Test environment:** Python integration tests use a live PostgreSQL database and existing delivery files.
7. **Security:** Credentials are stored outside the repository in local environment configuration.

These are known design limitations and opportunities for future development.

---

## 16. Future Enhancements

Potential improvements include:

- Incremental data loading
- Historical data tracking
- More advanced data quality rules
- Configurable invoice variance thresholds
- Stable source record identifiers
- Improved transactional delivery publishing
- Data quality dashboards
- Workflow orchestration with Prefect or Airflow
- Automated CI/CD using GitHub Actions
- Production-grade secrets management
- Larger datasets and performance testing

---

## 17. Skills Demonstrated

This project demonstrates practical experience with:

- Python scripting and automation
- PostgreSQL database management
- SQL joins, CTEs, window functions, CASE statements, and aggregations
- Financial invoice validation
- Data quality exception handling
- Invoice classification
- Purchase order reconciliation
- dbt staging, intermediate, and mart modeling
- dbt schema and singular tests
- Python integration testing
- Logging and exception handling
- CSV ingestion and delivery exports
- Git and GitHub version control
- End-to-end data pipeline design

---

## 18. Project Validation Summary

The final successful execution produced the following results:

| Validation | Result |
|---|---:|
| Python integration tests | 16/16 passed |
| dbt data tests | 11/11 passed |
| dbt build operations | 18/18 passed |
| Pipeline stages | 6/6 completed |
| Data quality findings | 7 |
| Accepted invoices | 3 |
| Rejected invoices | 3 |
| Review invoices | 2 |
| PO reconciliation records | 4 |

---

## 19. Repository

**GitHub Repository:**

[Enterprise Financial Data Processing & Quality Validation Pipeline](https://github.com/KishanJangid5/Enterprise_Financial_Data_Processing_Quality_Validation_Pipeline)

---

## Disclaimer

This project was developed independently for learning, demonstration, and portfolio purposes. All financial transaction records and business examples are synthetic. The project does not contain confidential information or represent the proprietary systems, data, or internal processes of PRGX or any other organization.

---

**Built with Python, PostgreSQL, SQL, and dbt.**
