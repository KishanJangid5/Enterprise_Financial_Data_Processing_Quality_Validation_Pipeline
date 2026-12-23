
import csv
import os
from datetime import datetime

DELIVERY_DIR = r"D:\PRGX_Data_Services\data\delivery"

files = {
    "accepted_invoices.csv": "Invoices that passed validation",
    "rejected_invoices.csv": "Invoices rejected by validation rules",
    "review_invoices.csv": "Invoices requiring further investigation",
    "po_reconciliation.csv": "Purchase order reconciliation report"
}

manifest_path = os.path.join(
    DELIVERY_DIR,
    "delivery_manifest.csv"
)

manifest_rows = []

for filename, description in files.items():

    file_path = os.path.join(DELIVERY_DIR, filename)

    if not os.path.exists(file_path):
        print(f"File not found: {filename}")
        continue

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        next(reader, None)  # Skip header row
        record_count = sum(1 for row in reader)

    manifest_rows.append([
        filename,
        record_count,
        description,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ])

with open(manifest_path, "w", newline="", encoding="utf-8") as file:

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
