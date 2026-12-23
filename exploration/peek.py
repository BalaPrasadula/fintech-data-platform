# This script calls the API once and gets 5 complaints for the given dates.
# If the request fails, it stops.
# The JSON reply is turned into Python data.
# Then we loop through the 5 complaints and print each ID and company name.

import requests

URL = "https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/"

params = {
    "date_received_min": "2026-11-02",
    "date_received_max": "2026-11-03",
    "size": 5,
}

response = requests.get(URL, params=params, timeout=30)
response.raise_for_status()
data = response.json()

print("Total for this day:", data["hits"]["total"]["value"])

for hit in data["hits"]["hits"]:
    complaint = hit["_source"]
    print(complaint["complaint_id"], "|", complaint["company"])