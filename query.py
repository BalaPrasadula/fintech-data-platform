import os
from pathlib import Path

import duckdb

DATA_DIR = Path(os.environ["DATA_DIR"])
ALL_FILES = DATA_DIR / "raw" / "*.json"

duckdb.sql(f"""
    SELECT issue, COUNT(*) AS complaints
    FROM '{ALL_FILES}'
    WHERE product = 'Checking or savings account'
    GROUP BY issue
    ORDER BY complaints DESC
    LIMIT 5
""").show()