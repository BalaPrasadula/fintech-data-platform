import os
from pathlib import Path

import duckdb

STORIES = Path(os.environ["DATA_DIR"]) / "stories.parquet"

duckdb.sql(f"""
    SELECT COUNT(*) AS all_stories,
           COUNT(DISTINCT story) AS different_stories
    FROM '{STORIES}'
""").show()

duckdb.sql(f"""
    SELECT LEFT(story, 80) AS story_start, COUNT(*) AS copies
    FROM '{STORIES}'
    GROUP BY story
    ORDER BY copies DESC
    LIMIT 5
""").show()