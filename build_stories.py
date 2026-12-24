import os
from pathlib import Path

import duckdb

DATA_DIR = Path(os.environ["DATA_DIR"])
ARCHIVE = DATA_DIR / "archive" / "*.csv"
STORIES = DATA_DIR / "stories.parquet"

duckdb.sql(f"""
    COPY (
        SELECT CAST("Complaint ID" AS VARCHAR) AS complaint_id,
               "Date received" AS date_received,
               "Product" AS product,
               "Issue" AS issue,
               "Company" AS company,
               "State" AS state,
               "Consumer complaint narrative" AS story
        FROM '{ARCHIVE}'
        WHERE "Consumer complaint narrative" IS NOT NULL
          AND "Product" IN (
              'Checking or savings account',
              'Credit card',
              'Money transfer, virtual currency, or money service',
              'Prepaid card'
          )
    )
    TO '{STORIES}' (FORMAT parquet)
""")

duckdb.sql(f"SELECT COUNT(*) AS stories FROM '{STORIES}'").show()
duckdb.sql(f"SELECT product, story FROM '{STORIES}' LIMIT 3").show()