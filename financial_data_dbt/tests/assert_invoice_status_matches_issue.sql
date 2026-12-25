SELECT *
FROM {{ ref('mart_invoice_classified') }}
WHERE
    (
        issue_type IN (
            'DUPLICATE_INVOICE',
            'MISSING_AMOUNT',
            'INVALID_VENDOR',
            'INVALID_PURCHASE_ORDER'
        )
        AND record_status <> 'REJECTED'
    )
    OR (
        issue_type = 'AMOUNT_VARIANCE'
        AND record_status <> 'REVIEW'
    )
    OR (
        issue_type = 'NO_ISSUE'
        AND record_status <> 'ACCEPTED'
    )