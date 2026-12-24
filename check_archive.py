import os
from pathlib import Path

import duckdb

ARCHIVE = Path(os.environ["DATA_DIR"]) / "archive" / "*.csv"

duckdb.sql(f"""
    SELECT product, COUNT(*) AS stories
    FROM '{ARCHIVE}'
    WHERE "Consumer complaint narrative" IS NOT NULL
    GROUP BY product
    ORDER BY stories DESC
""").show()