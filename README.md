# Fintech Data Platform

A personal project that collects US consumer complaints about cards, bank accounts and money transfers, and prepares them for analysis.

**Status:** Phase 1 (ingestion) is working. Storage and modeling are next.

## How it works

```
CFPB API -> collect every page -> check the count -> save one raw file per day
```

## Data source

[CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/), a free public API from a US government agency.

## Run it

You need [uv](https://docs.astral.sh/uv/) installed.

```bash
git clone https://github.com/BalaPrasadula/fintech-data-platform.git
cd fintech-data-platform
cp .env.example .env    # then set DATA_DIR to a folder on your computer
uv sync
uv run --env-file .env load_days.py
```

## What I found while testing the API

| Finding | What I did |
|---|---|
| The end date is included, although the docs say it is not | Use the same start and end date for one day |
| The `frm` offset alone returned page 1 again | Page with the API's `search_after` bookmarks |
| Credit reporting was 92% of complaints on the day I sampled | Load only four card and banking products |
| Requests sometimes time out | Retry up to 4 times, waiting longer each time |

## Design decisions

- **Safe to rerun:** each day replaces its own file, so there are no duplicates.
- **No partial files:** a day is saved only if the row count matches the API total.
- **Settings stay out of the code:** the data folder comes from an environment variable.

## Why I built this

TODO

## Next steps

- [ ] Logging
- [ ] Parquet files and DuckDB
- [ ] Daily Airflow job with a 30-day lookback
- [ ] dbt models and data tests