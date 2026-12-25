
SELECT
    TRIM(po_id) AS po_id,
    TRIM(vendor_id) AS vendor_id,
    po_amount
FROM {{ source('financial_raw', 'raw_purchase_orders') }}
