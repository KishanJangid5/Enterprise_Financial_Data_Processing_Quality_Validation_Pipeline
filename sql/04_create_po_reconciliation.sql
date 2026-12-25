
CREATE OR REPLACE VIEW vw_po_reconciliation AS

SELECT
    p.po_id,
    p.vendor_id,
    p.po_amount,

    COUNT(c.invoice_id) AS invoice_count,

    COUNT(c.invoice_amount) AS invoices_with_amount,

    COALESCE(
        SUM(c.invoice_amount), 0
    ) AS total_invoiced_amount,

    COALESCE(
        SUM(c.invoice_amount), 0
    ) - p.po_amount AS reconciliation_difference,

    CASE
        WHEN COUNT(c.invoice_id) = 0
            THEN 'NO_INVOICES'

        WHEN COUNT(c.invoice_id) <> COUNT(c.invoice_amount)
            THEN 'INCOMPLETE_DATA'

        WHEN SUM(c.invoice_amount) > p.po_amount
            THEN 'POTENTIAL_OVERBILLING'

        WHEN SUM(c.invoice_amount) < p.po_amount
            THEN 'UNDER_BILLED'

        ELSE 'BALANCED'
    END AS reconciliation_status

FROM raw_purchase_orders p

LEFT JOIN vw_invoice_classified c
    ON p.po_id = c.po_id
    AND c.record_status <> 'REJECTED'

GROUP BY
    p.po_id,
    p.vendor_id,
    p.po_amount;
