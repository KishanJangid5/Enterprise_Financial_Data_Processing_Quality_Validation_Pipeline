
import psycopg2
import os
from dotenv import load_dotenv

# Load database configuration
load_dotenv()

connection = None
cursor = None

try:
    # Connect to PostgreSQL
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )

    print("Connected to PostgreSQL successfully!\n")

    cursor = connection.cursor()

    queries = {
        "raw_invoices": "SELECT COUNT(*) FROM raw_invoices;",
        "raw_vendors": "SELECT COUNT(*) FROM raw_vendors;",
        "raw_purchase_orders": "SELECT COUNT(*) FROM raw_purchase_orders;"
    }

    print("DATABASE TABLE RECORD COUNTS")
    print("-----------------------------")

    for table_name, query in queries.items():

        cursor.execute(query)

        record_count = cursor.fetchone()[0]

        print(f"{table_name}: {record_count} records")

except Exception as error:
    print("Database operation failed:")
    print(error)

finally:
    if cursor:
        cursor.close()

    if connection:
        connection.close()
        print("\nDatabase connection closed.")
