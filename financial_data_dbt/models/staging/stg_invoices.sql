
SELECT
    TRIM(invoice_id) AS invoice_id,
    TRIM(vendor_id) AS vendor_id,
    TRIM(po_id) AS po_id,
    invoice_date,
    amount
FROM {{ source('financial_raw', 'raw_invoices') }}
