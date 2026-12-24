import os
from pathlib import Path

import duckdb

PARQUET = Path(os.environ["DATA_DIR"]) / "complaints.parquet"

duckdb.sql(f"""
    -- Step 1: count complaints for each product and company
    WITH counts AS (
        SELECT product, company, COUNT(*) AS complaints
        FROM '{PARQUET}'
        GROUP BY product, company
    ),
    -- Step 2: number the companies inside each product
    ranked AS (
        SELECT *,
               ROW_NUMBER() OVER (
                   PARTITION BY product
                   ORDER BY complaints DESC
               ) AS position
        FROM counts
    )
    -- Step 3: keep the top 3
    SELECT product, position, company, complaints
    FROM ranked
    WHERE position <= 3
    ORDER BY product, position
""").show()