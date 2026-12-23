import json
import os
import logging
import time
from pathlib import Path
import argparse
from datetime import date, timedelta

import requests

URL = "https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/"
DATA_DIR = Path(os.environ["DATA_DIR"])

DATA_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(DATA_DIR / "load_days.log"),
    ],
)
log = logging.getLogger("load_days")

PRODUCTS = [
    "Checking or savings account",
    "Credit card",
    "Money transfer, virtual currency, or money service",
    "Prepaid card",
]

def get_with_retry(params):
    for attempt in range(1, 5):
        try:
            response = requests.get(URL, params=params, timeout=60)
            response.raise_for_status()
            return response.json()
        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError):
            if attempt == 4:
                log.error("Gave up after 4 tries")
                raise
            wait = 5 * 2 ** (attempt - 1)
            log.warning(f"Try {attempt} failed. Waiting {wait} seconds")
            time.sleep(wait)

def load_day(day):
    # Start fresh for every day
    params = {
        "date_received_min": day,
        "date_received_max": day,
        "product": PRODUCTS,
        "size": 100,
        "sort": "created_date_desc",
    }
    complaints = []
    page = 1

    while True:
        data = get_with_retry(params)  

        for hit in data["hits"]["hits"]:
            complaints.append(hit["_source"])

        bookmarks = data["_meta"]["break_points"]
        next_page = str(page + 1)
        if next_page not in bookmarks:
            break

        bookmark = bookmarks[next_page]
        params["frm"] = page * 100
        params["search_after"] = f"{bookmark[0]}_{bookmark[1]}"
        page = page + 1

    # Do not save if the count is wrong
    total = data["hits"]["total"]["value"]
    if len(complaints) != total:
        raise ValueError(f"{day}: got {len(complaints)}, expected {total}")

    folder = DATA_DIR / "raw"
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / f"{day}.json", "w") as file:
        json.dump(complaints, file, indent=2)

    log.info(f"{day} saved {len(complaints)} complaints")


parser = argparse.ArgumentParser(description="Load CFPB complaints for a date range")
parser.add_argument("start", type=date.fromisoformat, help="First day, YYYY-MM-DD")
parser.add_argument("end", type=date.fromisoformat, help="Last day, YYYY-MM-DD")
args = parser.parse_args()

day = args.start
while day <= args.end:
    load_day(day.isoformat())
    day = day + timedelta(days=1)
