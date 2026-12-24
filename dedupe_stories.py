import os
from pathlib import Path

import duckdb

DATA_DIR = Path(os.environ["DATA_DIR"])
STORIES = DATA_DIR / "stories.parquet"
UNIQUE = DATA_DIR / "unique_stories.parquet"

duckdb.sql(f"""
    COPY (
        -- Number identical stories 1, 2, 3... and count the copies
        WITH numbered AS (
            SELECT *,
                   ROW_NUMBER() OVER (
                       PARTITION BY story
                       ORDER BY date_received, complaint_id
                   ) AS position,
                   COUNT(*) OVER (PARTITION BY story) AS copies
            FROM '{STORIES}'
        )
        -- Keep only the first of each
        SELECT complaint_id, date_received, product, issue,
               company, state, story, copies
        FROM numbered
        WHERE position = 1
    )
    TO '{UNIQUE}' (FORMAT parquet)
""")

duckdb.sql(f"SELECT COUNT(*) AS unique_stories FROM '{UNIQUE}'").show()