
import psycopg2
import os
from dotenv import load_dotenv

# Load environment variables from the project's .env file
load_dotenv()

try:
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )

    print("Connected to PostgreSQL successfully!")

    cursor = connection.cursor()

    cursor.execute("SELECT version();")

    database_version = cursor.fetchone()

    print("PostgreSQL version:")
    print(database_version[0])

    cursor.close()
    connection.close()

    print("Database connection closed.")

except Exception as error:
    print("Database connection failed:")
    print(error)
