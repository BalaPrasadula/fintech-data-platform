import os
from pathlib import Path

import duckdb

DATA_DIR = Path(os.environ["DATA_DIR"])
RAW = DATA_DIR / "raw"
PARQUET = DATA_DIR / "complaints.parquet"

# Read every JSON file and write one Parquet file
duckdb.sql(f"""
    COPY (SELECT * FROM '{RAW}/*.json')
    TO '{PARQUET}' (FORMAT parquet)
""")

# Check that no rows were lost
duckdb.sql(f"SELECT COUNT(*) AS complaints FROM '{PARQUET}'").show()

# Compare the sizes
json_size = 0
for file in RAW.glob("*.json"):
    json_size = json_size + file.stat().st_size
parquet_size = PARQUET.stat().st_size

print("JSON KB:   ", json_size // 1024)
print("Parquet KB:", parquet_size // 1024)
print("Times smaller:", round(json_size / parquet_size, 1))