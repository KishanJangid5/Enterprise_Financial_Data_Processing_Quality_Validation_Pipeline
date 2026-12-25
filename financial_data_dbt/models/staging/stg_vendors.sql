
SELECT
    TRIM(vendor_id) AS vendor_id,
    TRIM(vendor_name) AS vendor_name,
    TRIM(country) AS country
FROM {{ source('financial_raw', 'raw_vendors') }}
