
import csv
import os

BASE_DIR = r"D:\PRGX_Data_Services"
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

os.makedirs(RAW_DIR, exist_ok=True)

# Sample vendor records
vendors = [
    ["vendor_id", "vendor_name", "country"],
    ["V001", "ABC Technologies", "India"],
    ["V002", "Global Supplies", "USA"],
    ["V003", "Metro Services", "India"],
    ["V004", "Prime Solutions", "UK"],
]

# Sample purchase orders
purchase_orders = [
    ["po_id", "vendor_id", "po_amount"],
    ["PO101", "V001", 50000],
    ["PO102", "V002", 75000],
    ["PO103", "V003", 30000],
    ["PO104", "V004", 60000],
]

# Sample invoices
invoices = [
    ["invoice_id", "vendor_id", "po_id", "invoice_date", "amount"],
    ["INV001", "V001", "PO101", "2026-01-05", 50000],
    ["INV002", "V002", "PO102", "2026-01-07", 75000],
    ["INV003", "V003", "PO103", "2026-01-10", 32000],
    ["INV004", "V004", "PO104", "2026-01-12", 60000],
    ["INV004", "V004", "PO104", "2026-01-12", 60000],  # Duplicate
    ["INV005", "V001", "PO101", "2026-01-15", 25000],
    ["INV006", "V999", "PO999", "2026-01-18", 15000],  # Invalid vendor and PO
    ["INV007", "V002", "PO102", "2026-01-20", ""],      # Missing amount
]

def write_csv(filename, rows):
    path = os.path.join(RAW_DIR, filename)

    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print(f"Created: {path}")

write_csv("vendors.csv", vendors)
write_csv("purchase_orders.csv", purchase_orders)
write_csv("invoices.csv", invoices)

print("\nSample financial datasets generated successfully!")
