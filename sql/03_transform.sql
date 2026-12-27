-- ELT transform: dedupe latest record per customer, then MERGE into curated
MERGE INTO ANALYTICS.CURATED.CUSTOMERS AS target
USING (
    SELECT customer_id, name, LOWER(email) AS email, UPPER(country) AS country, updated_at
    FROM ANALYTICS.RAW.CUSTOMERS_RAW
    WHERE customer_id IS NOT NULL AND email IS NOT NULL
    QUALIFY ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC) = 1
) AS source
ON target.customer_id = source.customer_id
WHEN MATCHED AND source.updated_at > target.updated_at THEN
    UPDATE SET name = source.name, email = source.email,
               country = source.country, updated_at = source.updated_at
WHEN NOT MATCHED THEN
    INSERT (customer_id, name, email, country, updated_at)
    VALUES (source.customer_id, source.name, source.email, source.country, source.updated_at);
