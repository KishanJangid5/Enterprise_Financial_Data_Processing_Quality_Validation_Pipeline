CREATE OR REPLACE VIEW vw_invoice_enriched AS

SELECT
    i.invoice_id,
    i.vendor_id,
    v.vendor_name,
    v.country,
    i.po_id,
    i.invoice_date,
    i.amount AS invoice_amount,
    p.po_amount,
    i.amount - p.po_amount AS amount_difference

FROM raw_invoices i

LEFT JOIN raw_vendors v
    ON i.vendor_id = v.vendor_id

LEFT JOIN raw_purchase_orders p
    ON i.po_id = p.po_id;