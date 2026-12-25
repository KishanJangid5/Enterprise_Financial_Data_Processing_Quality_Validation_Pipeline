import os
import sys

import psycopg2
from dotenv import load_dotenv


PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

load_dotenv(os.path.join(PROJECT_DIR, ".env"))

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
    print("DATA QUALITY EXCEPTION SUMMARY")
    print("--------------------------------")

    query = """
        SELECT
            issue_type,
            COUNT(*) AS exception_count
        FROM vw_data_quality_exceptions
        GROUP BY issue_type
        ORDER BY issue_type;
    """

    cursor.execute(query)

    results = cursor.fetchall()

    total_exceptions = 0

    for issue_type, exception_count in results:
        print(f"{issue_type}: {exception_count}")
        total_exceptions += exception_count

    print("--------------------------------")
    print(f"Total exceptions: {total_exceptions}")

    print("\nData quality validation completed!")

except Exception as error:
    print("\nData quality validation failed:")
    print(error)
    sys.exit(1)

finally:
    if cursor:
        cursor.close()

    if connection:
        connection.close()
        print("\nDatabase connection closed.")