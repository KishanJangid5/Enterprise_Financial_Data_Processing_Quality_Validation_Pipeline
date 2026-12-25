
WITH invoice_checks AS (

    SELECT
        invoice_id,
        vendor_id,
        po_id,
        amount,
        po_amount,

        COUNT(*) OVER (
            PARTITION BY invoice_id
        ) AS invoice_count,

        CASE
            WHEN vendor_id IS NULL THEN TRUE
            ELSE FALSE
        END AS missing_vendor_id

    FROM {{ ref('int_invoice_enriched') }}

),

exceptions AS (

    SELECT invoice_id, 'MISSING_AMOUNT' AS issue_type
    FROM invoice_checks
    WHERE amount IS NULL

    UNION ALL

    SELECT invoice_id, 'INVALID_VENDOR'
    FROM invoice_checks
    WHERE NOT EXISTS (
        SELECT 1
        FROM {{ ref('stg_vendors') }} v
        WHERE v.vendor_id = invoice_checks.vendor_id
    )

    UNION ALL

    SELECT invoice_id, 'INVALID_PURCHASE_ORDER'
    FROM invoice_checks
    WHERE NOT EXISTS (
        SELECT 1
        FROM {{ ref('stg_purchase_orders') }} p
        WHERE p.po_id = invoice_checks.po_id
    )

    UNION ALL

    SELECT invoice_id, 'DUPLICATE_INVOICE'
    FROM invoice_checks
    WHERE invoice_count > 1

    UNION ALL

    SELECT invoice_id, 'AMOUNT_VARIANCE'
    FROM invoice_checks
    WHERE amount IS NOT NULL
      AND po_amount IS NOT NULL
      AND ABS(amount - po_amount) > 0

)

SELECT *
FROM exceptions
