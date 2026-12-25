CREATE OR REPLACE VIEW vw_accepted_invoices AS
SELECT
    invoice_id,
    vendor_id,
    vendor_name,
    po_id,
    invoice_date,
    invoice_amount,
    po_amount,
    amount_difference
FROM vw_invoice_classified
WHERE record_status = 'ACCEPTED';


CREATE OR REPLACE VIEW vw_rejected_invoices AS
SELECT
    invoice_id,
    vendor_id,
    vendor_name,
    po_id,
    invoice_date,
    invoice_amount,
    issue_type,
    record_status
FROM vw_invoice_classified
WHERE record_status = 'REJECTED';


CREATE OR REPLACE VIEW vw_review_invoices AS
SELECT
    invoice_id,
    vendor_id,
    vendor_name,
    po_id,
    invoice_date,
    invoice_amount,
    po_amount,
    amount_difference,
    issue_type
FROM vw_invoice_classified
WHERE record_status = 'REVIEW';