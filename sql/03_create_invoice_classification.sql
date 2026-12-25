
CREATE OR REPLACE VIEW vw_invoice_classified AS

WITH ranked_invoices AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY invoice_id
            ORDER BY invoice_date
        ) AS row_num
    FROM raw_invoices
),

invoice_checks AS (
    SELECT
        r.*,
        v.vendor_name,
        p.po_amount,
        r.amount - p.po_amount AS amount_difference,

        CASE
            WHEN r.row_num > 1 THEN 'DUPLICATE_INVOICE'
            WHEN r.amount IS NULL THEN 'MISSING_AMOUNT'
            WHEN v.vendor_id IS NULL THEN 'INVALID_VENDOR'
            WHEN p.po_id IS NULL THEN 'INVALID_PURCHASE_ORDER'
            WHEN r.amount <> p.po_amount THEN 'AMOUNT_VARIANCE'
            ELSE 'NO_ISSUE'
        END AS issue_type

    FROM ranked_invoices r

    LEFT JOIN raw_vendors v
        ON r.vendor_id = v.vendor_id

    LEFT JOIN raw_purchase_orders p
        ON r.po_id = p.po_id
)

SELECT
    invoice_id,
    vendor_id,
    vendor_name,
    po_id,
    invoice_date,
    amount AS invoice_amount,
    po_amount,
    amount_difference,
    issue_type,

    CASE
        WHEN issue_type IN (
            'DUPLICATE_INVOICE',
            'MISSING_AMOUNT',
            'INVALID_VENDOR',
            'INVALID_PURCHASE_ORDER'
        ) THEN 'REJECTED'

        WHEN issue_type = 'AMOUNT_VARIANCE'
            THEN 'REVIEW'

        ELSE 'ACCEPTED'
    END AS record_status

FROM invoice_checks;
