import os
import sys
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


PROJECT_DIR = Path(__file__).resolve().parent.parent
SQL_DIR = PROJECT_DIR / "sql"

load_dotenv(PROJECT_DIR / ".env")

SQL_FILES = [
    "01_create_enriched_view.sql",
    "02_create_data_quality_exceptions.sql",
    "03_create_invoice_classification.sql",
    "04_create_po_reconciliation.sql",
    "05_create_delivery_views.sql",
]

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

    for filename in SQL_FILES:
        sql_path = SQL_DIR / filename

        if not sql_path.exists():
            raise FileNotFoundError(f"SQL file not found: {sql_path}")

        with open(sql_path, "r", encoding="utf-8") as file:
            sql_query = file.read()

        cursor.execute(sql_query)
        print(f"Successfully executed: {filename}")

    connection.commit()
    print("\nAll SQL scripts executed successfully!")

except Exception as error:
    if connection:
        connection.rollback()

    print("\nSQL pipeline execution failed:")
    print(error)
    print("Database changes have been rolled back.")
    sys.exit(1)

finally:
    if cursor:
        cursor.close()

    if connection:
        connection.close()
        print("\nDatabase connection closed.")