import csv
import os
import sys
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


# --------------------------------------------------
# 1. Project paths and database configuration
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_DIR / "data" / "raw"

load_dotenv(PROJECT_DIR / ".env")


# --------------------------------------------------
# 2. Define CSV files, target tables and columns
# --------------------------------------------------

DATASETS = {
    "invoices.csv": {
        "table": "raw_invoices",
        "columns": (
            "invoice_id",
            "vendor_id",
            "po_id",
            "invoice_date",
            "amount",
        ),
    },
    "vendors.csv": {
        "table": "raw_vendors",
        "columns": (
            "vendor_id",
            "vendor_name",
            "country",
        ),
    },
    "purchase_orders.csv": {
        "table": "raw_purchase_orders",
        "columns": (
            "po_id",
            "vendor_id",
            "po_amount",
        ),
    },
}


# --------------------------------------------------
# 3. Read a CSV file into Python
# --------------------------------------------------

def read_csv_file(filename, columns):
    file_path = RAW_DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    records = []

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            record = tuple(
                row[column].strip() or None
                for column in columns
            )
            records.append(record)

    return records


# --------------------------------------------------
# 4. Connect to PostgreSQL and load the CSV files
# --------------------------------------------------

connection = None
cursor = None

try:
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT"),
    )

    cursor = connection.cursor()

    print("Connected to PostgreSQL successfully!\n")

    # Replace existing raw data inside this transaction.
    cursor.execute("""
        TRUNCATE TABLE
            raw_invoices,
            raw_vendors,
            raw_purchase_orders;
    """)

    # Load each CSV into its corresponding raw table.
    for filename, config in DATASETS.items():

        table_name = config["table"]
        columns = config["columns"]

        records = read_csv_file(filename, columns)

        column_names = ", ".join(columns)
        placeholders = ", ".join(["%s"] * len(columns))

        insert_query = f"""
            INSERT INTO {table_name} ({column_names})
            VALUES ({placeholders});
        """

        if records:
            cursor.executemany(insert_query, records)

        print(f"{filename} -> {table_name}: {len(records)} records loaded")

    # Save all three table loads together.
    connection.commit()

    print("\nCSV ingestion completed successfully!")

except Exception as error:

    if connection:
        connection.rollback()

    print("\nCSV ingestion failed:")
    print(error)
    print("Database changes have been rolled back.")
    sys.exit(1)

finally:

    if cursor:
        cursor.close()

    if connection:
        connection.close()
        print("\nDatabase connection closed.")