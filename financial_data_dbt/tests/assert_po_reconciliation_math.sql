SELECT *
FROM {{ ref('mart_po_reconciliation') }}
WHERE reconciliation_difference
      <> total_invoiced_amount - po_amount