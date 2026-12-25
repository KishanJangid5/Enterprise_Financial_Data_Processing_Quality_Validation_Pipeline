
import csv
import os
import sys
from pathlib import Path
from datetime import datetime


# 1. Define project and delivery paths

PROJECT_DIR = Path(__file__).resolve().parent.parent
DELIVERY_DIR = PROJECT_DIR / "data" / "delivery"


# 2. Define required delivery files

FILES = {
    "accepted_invoices.csv": "Invoices that passed validation",
    "rejected_invoices.csv": "Invoices rejected by validation rules",
    "review_invoices.csv": "Invoices requiring further investigation",
    "po_reconciliation.csv": "Purchase order reconciliation report",
}


def main():

    manifest_path = DELIVERY_DIR / "delivery_manifest.csv"
    manifest_rows = []

    try:

        # 3. Check delivery directory

        if not DELIVERY_DIR.exists():
            raise FileNotFoundError(
                f"Delivery directory not found: {DELIVERY_DIR}"
            )

        # 4. Count records in each delivery file

        for filename, description in FILES.items():

            file_path = DELIVERY_DIR / filename

            if not file_path.exists():
                raise FileNotFoundError(
                    f"Required delivery file not found: {file_path}"
                )

            with open(
                file_path,
                "r",
                newline="",
                encoding="utf-8-sig"
            ) as file:

                reader = csv.reader(file)
                next(reader, None)

                record_count = sum(1 for row in reader)

            manifest_rows.append([
                filename,
                record_count,
                description,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ])

        # 5. Generate delivery manifest

        with open(
            manifest_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "file_name",
                "record_count",
                "description",
                "generated_at"
            ])

            writer.writerows(manifest_rows)

        print("\nDelivery manifest created successfully!")
        print(f"Location: {manifest_path}")

    except Exception as error:

        print("\nDelivery manifest generation failed:")
        print(error)

        sys.exit(1)


if __name__ == "__main__":
    main()
