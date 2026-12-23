import requests

URL = "https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/"

PRODUCTS = [
    "Checking or savings account",
    "Credit card",
    "Money transfer, virtual currency, or money service",
    "Prepaid card",
]

params = {
    "date_received_min": "2026-11-02",
    "date_received_max": "2026-11-02",
    "product": PRODUCTS,
    "size": 1,
}

response = requests.get(URL, params=params, timeout=30)
response.raise_for_status()
data = response.json()

buckets = data["aggregations"]["product"]["product"]["buckets"]

for bucket in buckets:
    # YOUR LINE: print the product name and its count
    print(bucket["key"], "|", bucket["doc_count"])
print("Total for our products:", data["hits"]["total"]["value"])