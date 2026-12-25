
import csv
import os
import sys
import shutil
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


PROJECT_DIR = Path(__file__).resolve().parent.parent
DELIVERY_DIR = PROJECT_DIR / "data" / "delivery"
TEMP_DIR = DELIVERY_DIR / "_temp_exports"

load_dotenv(PROJECT_DIR / ".env")

EXPORTS = {
    "accepted_invoices.csv": """
        SELECT *
        FROM analytics.mart_invoice_classified
        WHERE record_status = 'ACCEPTED'
        ORDER BY invoice_id;
    """,
    "rejected_invoices.csv": """
        SELECT *
        FROM analytics.mart_invoice_classified
        WHERE record_status = 'REJECTED'
        ORDER BY invoice_id;
    """,
    "review_invoices.csv": """
        SELECT *
        FROM analytics.mart_invoice_classified
        WHERE record_status = 'REVIEW'
        ORDER BY invoice_id;
    """,
    "po_reconciliation.csv": """
        SELECT *
        FROM analytics.mart_po_reconciliation
        ORDER BY po_id;
    """,
}


def main():
    connection = None
    cursor = None

    try:
        DELIVERY_DIR.mkdir(parents=True, exist_ok=True)

        if TEMP_DIR.exists():
            shutil.rmtree(TEMP_DIR)

        TEMP_DIR.mkdir(parents=True)

        connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_PORT"),
        )

        cursor = connection.cursor()

        print("Connected to PostgreSQL successfully!\n")
        print("DBT MART DELIVERY EXPORT SUMMARY")
        print("--------------------------------")

        exported_files = []

        for filename, query in EXPORTS.items():
            cursor.execute(query)

            column_names = [
                description[0]
                for description in cursor.description
            ]

            records = cursor.fetchall()
            file_path = TEMP_DIR / filename

            with open(
                file_path,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as file:
                writer = csv.writer(file)
                writer.writerow(column_names)
                writer.writerows(records)

            exported_files.append(filename)

            print(f"{filename}: {len(records)} records exported")

        # Replace final delivery files only after all exports succeed.
        for filename in exported_files:
            source = TEMP_DIR / filename
            destination = DELIVERY_DIR / filename
            source.replace(destination)

        print("\nAll dbt mart delivery files exported successfully!")

    except Exception as error:
        print("\nDelivery export failed:")
        print(error)
        sys.exit(1)

    finally:
        if cursor:
            cursor.close()

        if connection:
            connection.close()
            print("\nDatabase connection closed.")

        if TEMP_DIR.exists():
            shutil.rmtree(TEMP_DIR, ignore_errors=True)


if __name__ == "__main__":
    main()
