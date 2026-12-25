
import os
import unittest
import csv
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


PROJECT_DIR = Path(__file__).resolve().parent.parent
DELIVERY_DIR = PROJECT_DIR / "data" / "delivery"

load_dotenv(PROJECT_DIR / ".env")


class TestFinancialPipeline(unittest.TestCase):

    def setUp(self):
        self.connection = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_PORT"),
        )
        self.cursor = self.connection.cursor()

    def tearDown(self):
        self.cursor.close()
        self.connection.close()

    def check_record_count(self, table_name, expected_count):
        self.cursor.execute(f"SELECT COUNT(*) FROM {table_name};")
        actual_count = self.cursor.fetchone()[0]

        self.assertEqual(
            actual_count,
            expected_count,
            f"{table_name}: expected {expected_count}, got {actual_count}"
        )

    # Database record-count tests

    def test_raw_invoice_count(self):
        self.check_record_count("raw_invoices", 8)

    def test_raw_vendor_count(self):
        self.check_record_count("raw_vendors", 4)

    def test_raw_purchase_order_count(self):
        self.check_record_count("raw_purchase_orders", 4)

    def test_accepted_invoice_count(self):
        self.check_record_count("vw_accepted_invoices", 3)

    def test_rejected_invoice_count(self):
        self.check_record_count("vw_rejected_invoices", 3)

    def test_review_invoice_count(self):
        self.check_record_count("vw_review_invoices", 2)

    # Data-quality exception tests

    def test_total_exception_count(self):
        self.cursor.execute(
            "SELECT COUNT(*) FROM vw_data_quality_exceptions;"
        )
        self.assertEqual(self.cursor.fetchone()[0], 7)

    def test_duplicate_invoice_count(self):
        self.cursor.execute("""
            SELECT COUNT(*)
            FROM vw_data_quality_exceptions
            WHERE issue_type = 'DUPLICATE_INVOICE';
        """)
        self.assertEqual(self.cursor.fetchone()[0], 2)

    def test_missing_amount_count(self):
        self.cursor.execute("""
            SELECT COUNT(*)
            FROM vw_data_quality_exceptions
            WHERE issue_type = 'MISSING_AMOUNT';
        """)
        self.assertEqual(self.cursor.fetchone()[0], 1)

    def test_invalid_vendor_count(self):
        self.cursor.execute("""
            SELECT COUNT(*)
            FROM vw_data_quality_exceptions
            WHERE issue_type = 'INVALID_VENDOR';
        """)
        self.assertEqual(self.cursor.fetchone()[0], 1)

    def test_invalid_po_count(self):
        self.cursor.execute("""
            SELECT COUNT(*)
            FROM vw_data_quality_exceptions
            WHERE issue_type = 'INVALID_PURCHASE_ORDER';
        """)
        self.assertEqual(self.cursor.fetchone()[0], 1)

    def test_amount_variance_count(self):
        self.cursor.execute("""
            SELECT COUNT(*)
            FROM vw_data_quality_exceptions
            WHERE issue_type = 'AMOUNT_VARIANCE';
        """)
        self.assertEqual(self.cursor.fetchone()[0], 2)

    # Delivery-file tests

    def check_delivery_file(self, filename, expected_count):
        file_path = DELIVERY_DIR / filename

        self.assertTrue(
            file_path.exists(),
            f"Delivery file missing: {filename}"
        )

        with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.reader(file)
            next(reader, None)
            actual_count = sum(1 for row in reader)

        self.assertEqual(
            actual_count,
            expected_count,
            f"{filename}: expected {expected_count}, got {actual_count}"
        )

    def test_accepted_delivery_file(self):
        self.check_delivery_file("accepted_invoices.csv", 3)

    def test_rejected_delivery_file(self):
        self.check_delivery_file("rejected_invoices.csv", 3)

    def test_review_delivery_file(self):
        self.check_delivery_file("review_invoices.csv", 2)

    def test_po_reconciliation_file(self):
        self.check_delivery_file("po_reconciliation.csv", 4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
