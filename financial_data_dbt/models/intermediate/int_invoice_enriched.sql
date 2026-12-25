
SELECT
    i.invoice_id,
    i.vendor_id,
    v.vendor_name,
    v.country,
    i.po_id,
    i.invoice_date,
    i.amount,
    p.po_amount,
    CASE
        WHEN i.invoice_id IS NULL THEN 'MISSING_INVOICE_ID'
        WHEN i.amount IS NULL THEN 'MISSING_AMOUNT'
        WHEN v.vendor_id IS NULL THEN 'INVALID_VENDOR'
        WHEN p.po_id IS NULL THEN 'INVALID_PURCHASE_ORDER'
        ELSE 'VALID'
    END AS basic_validation_status
FROM {{ ref('stg_invoices') }} i
LEFT JOIN {{ ref('stg_vendors') }} v
    ON i.vendor_id = v.vendor_id
LEFT JOIN {{ ref('stg_purchase_orders') }} p
    ON i.po_id = p.po_id
