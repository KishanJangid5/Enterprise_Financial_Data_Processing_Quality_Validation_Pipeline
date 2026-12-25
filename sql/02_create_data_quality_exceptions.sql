
CREATE OR REPLACE VIEW vw_data_quality_exceptions AS

-- 1. Identify duplicate invoice records
SELECT
    invoice_id,
    'DUPLICATE_INVOICE' AS issue_type,
    'Invoice ID appears more than once' AS issue_details
FROM raw_invoices
WHERE invoice_id IN (
    SELECT invoice_id
    FROM raw_invoices
    GROUP BY invoice_id
    HAVING COUNT(*) > 1
)

UNION ALL

-- 2. Identify missing invoice amounts
SELECT
    invoice_id,
    'MISSING_AMOUNT',
    'Invoice amount is missing'
FROM raw_invoices
WHERE amount IS NULL

UNION ALL

-- 3. Identify invalid vendor references
SELECT
    i.invoice_id,
    'INVALID_VENDOR',
    'Vendor ID does not exist in vendor table'
FROM raw_invoices i
LEFT JOIN raw_vendors v
    ON i.vendor_id = v.vendor_id
WHERE v.vendor_id IS NULL

UNION ALL

-- 4. Identify invalid purchase order references
SELECT
    i.invoice_id,
    'INVALID_PURCHASE_ORDER',
    'Purchase order ID does not exist'
FROM raw_invoices i
LEFT JOIN raw_purchase_orders p
    ON i.po_id = p.po_id
WHERE p.po_id IS NULL

UNION ALL

-- 5. Identify invoice-to-PO amount differences
SELECT
    invoice_id,
    'AMOUNT_VARIANCE',
    'Invoice amount differs from purchase order amount'
FROM vw_invoice_enriched
WHERE amount_difference IS NOT NULL
  AND amount_difference <> 0;
