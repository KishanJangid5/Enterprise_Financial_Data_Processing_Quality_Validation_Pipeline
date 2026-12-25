&#x20;\<div align="center">

# 🏢 Enterprise Financial Data Processing & Quality Validation Pipeline

### An End-to-End Data Engineering & Data Quality Project

**Building an automated financial data pipeline to ingest, validate, transform, reconcile, and deliver invoice data using Python, PostgreSQL, SQL, and dbt.**

\<p>
&#x20; \<img src="[https://img.shields.io/badge/Project-Data%20Engineering-3776AB?style=for-the-badge](https://img.shields.io/badge/Project-Data%20Engineering-3776AB?style=for-the-badge)" alt="Data Engineering"/>
&#x20; \<img src="[https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python"/>
&#x20; \<img src="[https://img.shields.io/badge/Database-PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white](https://img.shields.io/badge/Database-PostgreSQL-4169E1?style=for-the-badge\&logo=postgresql\&logoColor=white)" alt="PostgreSQL"/>
&#x20; \<img src="[https://img.shields.io/badge/Transformation-dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white](https://img.shields.io/badge/Transformation-dbt-FF694B?style=for-the-badge\&logo=dbt\&logoColor=white)" alt="dbt"/>
&#x20; \<img src="[https://img.shields.io/badge/Testing-Unittest-2EA44F?style=for-the-badge](https://img.shields.io/badge/Testing-Unittest-2EA44F?style=for-the-badge)" alt="Testing"/>
\</p>

\<p>
&#x20; \<a href="[https://github.com/KishanJangid5/Enterprise_Financial_Data_Processing_Quality_Validation_Pipeline](https://github.com/KishanJangid5/Enterprise_Financial_Data_Processing_Quality_Validation_Pipeline)">
&#x20;   \<img src="[https://img.shields.io/badge/GitHub-Repository-181717?style=flat&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-Repository-181717?style=flat\&logo=github\&logoColor=white)" alt="GitHub Repository"/>
&#x20; \</a>
&#x20; \<a href="[https://github.com/KishanJangid5](https://github.com/KishanJangid5)">
&#x20;   \<img src="[https://img.shields.io/badge/GitHub-My%20Profile-181717?style=flat&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-My%20Profile-181717?style=flat\&logo=github\&logoColor=white)" alt="GitHub Profile"/>
&#x20; \</a>
\</p>

\</div>

---

## 📌 About This Project

Welcome to my **Enterprise Financial Data Processing & Quality Validation Pipeline** project!

This project demonstrates an end-to-end data engineering workflow for processing financial invoice data.

The pipeline ingests invoice, vendor, and purchase order records from CSV files, loads them into PostgreSQL, applies SQL-based transformations, identifies data quality issues, performs purchase order reconciliation, and generates structured delivery files.

The project uses **Python, PostgreSQL, SQL, and dbt** to demonstrate how raw financial data can be transformed into validated and categorized datasets.

The objective is to build a reliable and automated data processing workflow while maintaining data quality, traceability, and consistency.

**Important:** This is an independently developed portfolio project using synthetic sample data. It is not PRGX's internal system, implementation, or proprietary business logic.

## 🎯 Project Objectives

| Objective              | Description                                                                       |
| :--------------------- | :-------------------------------------------------------------------------------- |
| Data Ingestion         | Load invoice, vendor, and purchase order CSV files into PostgreSQL                |
| Data Validation        | Identify missing values, duplicates, invalid references, and amount discrepancies |
| Data Transformation    | Create structured and enriched datasets using SQL                                 |
| Invoice Classification | Categorize invoices as Accepted, Rejected, or Review                              |
| PO Reconciliation      | Compare purchase order amounts against invoiced amounts                           |
| dbt Transformation     | Build staging, intermediate, and mart models                                      |
| Automated Testing      | Validate data using Python unit tests and dbt tests                               |
| Pipeline Automation    | Execute all processing stages through a single Python orchestrator                |
| Data Delivery          | Export categorized invoice records and reconciliation results                     |
| Logging                | Maintain execution logs for pipeline monitoring                                   |

## 📂 Dataset Overview

The project uses **synthetic financial transaction data** generated through Python.

Three CSV files are used as input datasets.

| Dataset         | Description                 | Records |
| :-------------- | :-------------------------- | ------: |
| Invoices        | Invoice transaction details |       8 |
| Vendors         | Vendor master information   |       4 |
| Purchase Orders | Purchase order details      |       4 |
| **Total**       | **Input records**           |  **16** |

### 📊 Dataset Attributes

**1. Invoices**

| Column       | Description              |
| :----------- | :----------------------- |
| invoice_id   | Unique invoice reference |
| vendor_id    | Vendor reference         |
| po_id        | Purchase order reference |
| invoice_date | Invoice transaction date |
| amount       | Invoice amount           |

**2. Vendors**

| Column      | Description      |
| :---------- | :--------------- |
| vendor_id   | Vendor reference |
| vendor_name | Vendor name      |
| country     | Vendor country   |

**3. Purchase Orders**

| Column    | Description                    |
| :-------- | :----------------------------- |
| po_id     | Purchase order reference       |
| vendor_id | Associated vendor              |
| po_amount | Approved purchase order amount |

### ⚠️ Intentional Data Quality Issues

The synthetic dataset includes deliberately introduced data quality scenarios to demonstrate validation and exception handling.

| Issue                  | Description                                           |
| :--------------------- | :---------------------------------------------------- |
| Duplicate Invoice      | Duplicate invoice reference                           |
| Invalid Vendor         | Invoice references a vendor that does not exist       |
| Invalid Purchase Order | Invoice references an invalid PO                      |
| Missing Amount         | Invoice amount is missing                             |
| Amount Variance        | Invoice amount differs from its purchase order amount |

These scenarios allow the pipeline to demonstrate how financial records can be identified, classified, and handled before downstream delivery.

## 🧠 Analytical & Processing Areas

\<table>
&#x20; \<tr>
&#x20;   \<td width="50%">
&#x20;     \<h3>🔹 Data Ingestion\</h3>
&#x20;     \<ul>
&#x20;       \<li>CSV file processing\</li>
&#x20;       \<li>Python database connectivity\</li>
&#x20;       \<li>PostgreSQL loading\</li>
&#x20;       \<li>Transaction management\</li>
&#x20;     \</ul>
&#x20;   \</td>
&#x20;   \<td width="50%">
&#x20;     \<h3>🔹 Data Quality\</h3>
&#x20;     \<ul>
&#x20;       \<li>Duplicate detection\</li>
&#x20;       \<li>Missing-value validation\</li>
&#x20;       \<li>Referential validation\</li>
&#x20;       \<li>Amount variance checks\</li>
&#x20;     \</ul>
&#x20;   \</td>
&#x20; \</tr>
&#x20; \<tr>
&#x20;   \<td width="50%">
&#x20;     \<h3>🔹 Data Transformation\</h3>
&#x20;     \<ul>
&#x20;       \<li>SQL transformations\</li>
&#x20;       \<li>dbt staging models\</li>
&#x20;       \<li>Intermediate models\</li>
&#x20;       \<li>Data marts\</li>
&#x20;     \</ul>
&#x20;   \</td>
&#x20;   \<td width="50%">
&#x20;     \<h3>🔹 Financial Reconciliation\</h3>
&#x20;     \<ul>
&#x20;       \<li>Invoice classification\</li>
&#x20;       \<li>PO-level aggregation\</li>
&#x20;       \<li>Amount comparison\</li>
&#x20;       \<li>Reconciliation status\</li>
&#x20;     \</ul>
&#x20;   \</td>
&#x20; \</tr>
&#x20; \<tr>
&#x20;   \<td width="50%">
&#x20;     \<h3>🔹 Automated Testing\</h3>
&#x20;     \<ul>
&#x20;       \<li>Python unit testing\</li>
&#x20;       \<li>dbt schema tests\</li>
&#x20;       \<li>Custom SQL tests\</li>
&#x20;       \<li>Data consistency checks\</li>
&#x20;     \</ul>
&#x20;   \</td>
&#x20;   \<td width="50%">
&#x20;     \<h3>🔹 Data Delivery\</h3>
&#x20;     \<ul>
&#x20;       \<li>CSV exports\</li>
&#x20;       \<li>Delivery manifest\</li>
&#x20;       \<li>Execution logging\</li>
&#x20;       \<li>Pipeline orchestration\</li>
&#x20;     \</ul>
&#x20;   \</td>
&#x20; \</tr>
\</table>

## ⚙️ Technology Stack

\<p>
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python"/>
&#x20; \<img src="[https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge\&logo=postgresql\&logoColor=white)" alt="PostgreSQL"/>
&#x20; \<img src="[https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=sqlite&logoColor=white](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge\&logo=sqlite\&logoColor=white)" alt="SQL"/>
&#x20; \<img src="[https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white](https://img.shields.io/badge/dbt-FF694B?style=for-the-badge\&logo=dbt\&logoColor=white)" alt="dbt"/>
&#x20; \<img src="[https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white](https://img.shields.io/badge/Git-F05032?style=for-the-badge\&logo=git\&logoColor=white)" alt="Git"/>
&#x20; \<img src="[https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-181717?style=for-the-badge\&logo=github\&logoColor=white)" alt="GitHub"/>
&#x20; \<img src="[https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white](https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge\&logo=visualstudiocode\&logoColor=white)" alt="VS Code"/>
\</p>

| Technology    | Purpose                                             |
| :------------ | :-------------------------------------------------- |
| Python        | Core programming and pipeline orchestration         |
| PostgreSQL    | Relational database for raw and transformed data    |
| SQL           | Data transformation, validation, and reconciliation |
| dbt Core      | Modular data transformation and testing             |
| psycopg2      | Python-to-PostgreSQL connectivity                   |
| python-dotenv | Environment variable management                     |
| unittest      | Python automated testing                            |
| Git           | Version control                                     |
| GitHub        | Source code hosting and project documentation       |
| VS Code       | Development environment                             |
| pgAdmin 4     | PostgreSQL database management                      |

## 🔄 Project Workflow

The following diagram illustrates the complete automated financial data processing pipeline.

```mermaid
flowchart TD
    A["📁 Generate Sample CSV Data"] --> B["📥 Load CSV Files"]
    B --> C["🗄️ PostgreSQL Raw Tables"]
    C --> D["⚙️ SQL Transformations"]
    D --> E["🔍 Data Quality Validation"]
    E --> F["🧱 dbt Build and Tests"]
    F --> G["📊 Invoice Classification"]
    F --> H["💰 PO Reconciliation"]
    G --> I["📤 Delivery File Export"]
    H --> I
    I --> J["📋 Delivery Manifest"]
    J --> K["✅ Pipeline Completed"]
```

### Pipeline Execution Stages

| Stage | Process                 | Description                                            |
| :---: | :---------------------- | :----------------------------------------------------- |
|   1   | CSV Ingestion           | Loads raw invoice, vendor, and PO data                 |
|   2   | SQL Transformation      | Executes SQL transformation scripts                    |
|   3   | Data Quality Validation | Identifies data quality exceptions                     |
|   4   | dbt Build and Tests     | Builds models and executes automated tests             |
|   5   | Delivery Exports        | Generates categorized invoice and reconciliation files |
|   6   | Delivery Manifest       | Creates a manifest containing output file details      |

All six stages are orchestrated through a single Python script.

## 📊 Data Quality Results

The pipeline successfully identified **7 data quality findings** across the synthetic invoice dataset.

| Data Quality Issue     | Findings |
| :--------------------- | -------: |
| AMOUNT_VARIANCE        |        2 |
| DUPLICATE_INVOICE      |        2 |
| INVALID_PURCHASE_ORDER |        1 |
| INVALID_VENDOR         |        1 |
| MISSING_AMOUNT         |        1 |
| **Total Findings**     |    **7** |

A single invoice can contain more than one quality issue. Therefore, the number of findings is not necessarily equal to the number of affected invoices.

### Invoice Classification Results

Invoices are categorized into three processing outcomes.

| Classification | Records | Description                                      |
| :------------- | ------: | :----------------------------------------------- |
| ACCEPTED       |       3 | Records passing the implemented validation rules |
| REJECTED       |       3 | Records with critical data quality issues        |
| REVIEW         |       2 | Records requiring further investigation          |
| **Total**      |   **8** | **Invoice records processed**                    |

Amount discrepancies are categorized for review rather than automatically rejected.

## 💰 Purchase Order Reconciliation

The pipeline compares invoice totals against their associated purchase order amounts.

| Purchase Order | PO Amount | Invoiced Amount | Difference |
| :------------- | --------: | --------------: | ---------: |
| PO101          |    50,000 |          75,000 |    +25,000 |
| PO102          |    75,000 |          75,000 |          0 |
| PO103          |    30,000 |          32,000 |     +2,000 |
| PO104          |    60,000 |          60,000 |          0 |

The reconciliation process identifies differences between purchase order values and invoiced amounts.

A positive difference is flagged as potential overbilling for further investigation. It is not, by itself, proof of an incorrect invoice, because purchase order amendments and business rules may affect the expected amount.

## 🧱 dbt Data Transformation

The project uses dbt Core to organize SQL transformations into modular data models.

### dbt Model Architecture

| Layer        | Purpose                                        | Models                                            |
| :----------- | :--------------------------------------------- | :------------------------------------------------ |
| Staging      | Clean and standardize raw source data          | stg_invoices, stg_vendors, stg_purchase_orders    |
| Intermediate | Enrich invoice records and identify exceptions | int_invoice_enriched, int_data_quality_exceptions |
| Marts        | Create business-ready outputs                  | mart_invoice_classified, mart_po_reconciliation   |

### dbt Testing

The project includes:

- Not-null tests
- Accepted-values tests
- Unique-value tests
- Custom invoice classification validation
- Custom PO reconciliation calculation validation

The dbt build executes model creation and associated tests as part of the automated workflow.

## ✅ Testing & Execution Results

The project was tested through both Python unit tests and dbt tests.

### Python Unit Testing

| Test Category                 |         Result |
| :---------------------------- | -------------: |
| Raw invoice count             |           PASS |
| Raw vendor count              |           PASS |
| Raw PO count                  |           PASS |
| Accepted invoice count        |           PASS |
| Rejected invoice count        |           PASS |
| Review invoice count          |           PASS |
| Data quality exception checks |           PASS |
| Delivery file record counts   |           PASS |
| **Total Python Tests**        | **16/16 PASS** |

### dbt Build Results

| Component                   |      Result |
| :-------------------------- | ----------: |
| dbt Models                  |           7 |
| dbt Data Tests              |          11 |
| Total Successful Operations |   **18/18** |
| dbt Build Status            | **SUCCESS** |

### Final Pipeline Status

\<details>
\<summary>\<b>📋 View End-to-End Pipeline Results\</b>\</summary>

```text
==================================================
ENTERPRISE FINANCIAL DATA PROCESSING PIPELINE
==================================================

STAGE 1: CSV DATA INGESTION
Status: SUCCESS
Invoices Loaded: 8
Vendors Loaded: 4
Purchase Orders Loaded: 4

STAGE 2: SQL TRANSFORMATIONS
Status: SUCCESS
SQL Scripts Executed: 5

STAGE 3: DATA QUALITY VALIDATION
Status: SUCCESS
Total Findings: 7

STAGE 4: DBT BUILD AND TESTS
Status: SUCCESS
Successful Operations: 18/18

STAGE 5: DELIVERY FILE EXPORTS
Status: SUCCESS
Accepted Invoices: 3
Rejected Invoices: 3
Review Invoices: 2
PO Reconciliation: 4

STAGE 6: DELIVERY MANIFEST
Status: SUCCESS
Manifest Generated Successfully

==================================================
PIPELINE COMPLETED SUCCESSFULLY!
==================================================
```

\</details>

## 📁 Repository Structure

```text
Enterprise_Financial_Data_Processing_Quality_Validation_Pipeline/
│
├── 📂 data/
│   ├── 📂 raw/
│   │   ├── invoices.csv
│   │   ├── vendors.csv
│   │   └── purchase_orders.csv
│   │
│   ├── 📂 processed/
│   ├── 📂 rejected/
│   │
│   └── 📂 delivery/
│       ├── accepted_invoices.csv
│       ├── rejected_invoices.csv
│       ├── review_invoices.csv
│       ├── po_reconciliation.csv
│       └── delivery_manifest.csv
│
├── 📂 python/
│   ├── generate_sample_data.py
│   ├── create_delivery_manifest.py
│   ├── db_connection.py
│   ├── check_table_counts.py
│   ├── load_csv_to_postgres.py
│   ├── run_sql_pipeline.py
│   ├── validate_data_quality.py
│   ├── export_delivery_files.py
│   ├── run_pipeline.py
│   └── pipeline_logger.py
│
├── 📂 sql/
│   ├── 01_create_enriched_view.sql
│   ├── 02_create_data_quality_exceptions.sql
│   ├── 03_create_invoice_classification.sql
│   ├── 04_create_po_reconciliation.sql
│   └── 05_create_delivery_views.sql
│
├── 📂 financial_data_dbt/
│   ├── 📂 models/
│   │   ├── 📂 staging/
│   │   ├── 📂 intermediate/
│   │   └── 📂 marts/
│   ├── 📂 tests/
│   ├── 📂 macros/
│   ├── 📂 seeds/
│   ├── 📂 snapshots/
│   ├── dbt_project.yml
│   └── README.md
│
├── 📂 tests/
│   └── test_pipeline.py
│
├── 📂 logs/
│
├── 📄 .gitignore
├── 📄 README.md
└── 📄 requirements.txt
```

## 🚀 How to Run This Project

Follow these steps to execute the project on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/KishanJangid5/Enterprise_Financial_Data_Processing_Quality_Validation_Pipeline.git
```

### 2. Navigate to the Project Directory

```bash
cd Enterprise_Financial_Data_Processing_Quality_Validation_Pipeline
```

### 3. Create and Activate a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 5. Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE prgx_data_services;
```

Connect to the database and create the raw tables:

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

### 6. Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_NAME=prgx_data_services
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
DB_PORT=5432
```

Use your own local PostgreSQL credentials. Do not commit `.env` to GitHub.

### 7. Configure dbt

Install the PostgreSQL adapter if it is not already installed:

```powershell
pip install dbt-core dbt-postgres
```

Configure your dbt profile in:

```text
%USERPROFILE%\.dbt\profiles.yml
```

Example configuration:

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

Set the password environment variable in your PowerShell session:

```powershell
$env:DBT_PASSWORD = "your_postgresql_password"
```

The dbt profile uses this environment variable independently of the Python `.env` file.

### 8. Verify dbt Connection

Navigate to the dbt project:

```powershell
cd financial_data_dbt
```

Run:

```powershell
dbt debug
```

Return to the project root:

```powershell
cd ..
```

### 9. Execute the Complete Pipeline

From the project root, run:

```powershell
python .\python\run_pipeline.py
```

The orchestrator executes all six pipeline stages automatically.

### 10. Run Python Unit Tests

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```

### 11. Check Generated Delivery Files

Navigate to:

```text
data/delivery/
```

The pipeline generates:

- `accepted_invoices.csv`
- `rejected_invoices.csv`
- `review_invoices.csv`
- `po_reconciliation.csv`
- `delivery_manifest.csv`

## 📖 Explore Project Files

\<details> \<summary>\<b>🐍 View Python Scripts\</b>\</summary>

The Python directory contains scripts for:

- Generating synthetic financial datasets.
- Connecting to PostgreSQL.
- Loading CSV files into raw database tables.
- Executing SQL transformations.
- Validating data quality.
- Running dbt models and tests.
- Exporting processed delivery files.
- Generating the delivery manifest.
- Orchestrating the complete pipeline.
- Maintaining pipeline logs.

\</details>

\<details> \<summary>\<b>🗄️ View SQL Transformations\</b>\</summary>

The SQL directory contains five scripts covering:

1. Invoice enrichment.
2. Data quality exception identification.
3. Invoice classification.
4. Purchase order reconciliation.
5. Delivery views.

\</details>

\<details> \<summary>\<b>🧱 View dbt Models\</b>\</summary>

The dbt project contains staging, intermediate, and mart models.

It also includes schema-level tests and custom SQL tests to validate classification and reconciliation logic.

\</details>

\<details> \<summary>\<b>📤 View Delivery Outputs\</b>\</summary>

The delivery directory contains the final categorized invoice files, PO reconciliation output, and delivery manifest.

These files represent the outputs of the automated processing workflow.

\</details>

## 🛡️ Data Quality & Reliability Considerations

The project demonstrates several data processing and reliability practices:

- Raw data is retained for traceability.
- Data quality issues are identified through separate validation logic.
- Invoice discrepancies are classified for review rather than automatically treated as confirmed errors.
- Database loading uses transaction handling and rollback on failure.
- SQL transformation scripts execute within a transaction.
- Pipeline stages return failure status when processing errors occur.
- Logging captures execution information.
- Automated tests verify expected record counts and business rules.
- Sensitive credentials are excluded from source control.

## ⚠️ Project Limitations

This is a portfolio-scale implementation using a small synthetic dataset.

Some areas that could be improved for production-scale workloads include:

- Incremental data processing instead of full refresh.
- More robust atomic delivery of multiple output files.
- Stable source-row identifiers for deterministic duplicate handling.
- Expanded handling of incomplete reconciliation data.
- Configurable business thresholds and validation rules.
- Larger datasets and performance testing.
- Production-grade monitoring and alerting.

The current PO reconciliation logic excludes rejected invoice records. A reconciliation difference is an investigation flag, not proof of overbilling.

## 💡 Key Learning Outcomes

Through this project, I gained practical experience in:

- Designing an end-to-end data engineering pipeline.
- Working with relational databases using PostgreSQL.
- Writing SQL transformations and validation queries.
- Connecting Python applications to PostgreSQL.
- Loading and processing CSV datasets.
- Implementing transaction management and rollback.
- Building modular data models using dbt.
- Developing data quality validation rules.
- Performing invoice classification and PO reconciliation.
- Writing Python unit tests and dbt tests.
- Automating multi-stage workflows.
- Implementing logging and error handling.
- Managing project code using Git and GitHub.
- Documenting technical workflows and project results.

## 🔮 Future Improvements

- Implement incremental data loading.
- Introduce orchestration using Apache Airflow or Prefect.
- Add configurable data quality thresholds.
- Improve reconciliation handling for incomplete records.
- Implement automated alerts and monitoring.
- Add larger datasets for scalability testing.
- Build an interactive reporting dashboard using Power BI.
- Add CI/CD workflows using GitHub Actions.
- Extend the pipeline to support additional financial datasets.

## 👨‍💻 About Me

\<div align="center">

### Kishan Jangid

**Aspiring Data Engineer | Python | SQL | PostgreSQL | dbt**

MCA Student at MIT-WPU, Pune

I am passionate about Data Engineering, SQL, Python, databases, and data analytics. I enjoy building practical projects, solving data-related problems, and developing reliable data processing workflows through hands-on learning.

\<p>   \<a href="[https://github.com/KishanJangid5](https://github.com/KishanJangid5)">     \<img src="[https://img.shields.io/badge/GitHub-Visit%20Profile-181717?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-Visit%20Profile-181717?style=for-the-badge\&logo=github\&logoColor=white)" alt="GitHub"/>   \</a>   \<a href="[https://www.linkedin.com/in/kishanjangid/](https://www.linkedin.com/in/kishanjangid/)">     \<img src="[https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge\&logo=linkedin\&logoColor=white)" alt="LinkedIn"/>   \</a> \</p>

\</div>

---

\<div align="center">

**⭐ If you find this project interesting, consider giving it a star!**

*Turning raw financial data into reliable, actionable information.*

### 🚀 Ingest. Validate. Transform. Deliver.

\</div>
