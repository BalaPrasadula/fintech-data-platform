import requests

URL = "https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/"

PRODUCTS = [
    "Checking or savings account",
    "Credit card",
    "Money transfer, virtual currency, or money service",
    "Prepaid card",
]

def get_page_ids(start):
    params = {
        "date_received_min": "2026-11-02",
        "date_received_max": "2026-11-02",
        "product": PRODUCTS,
        "size": 100,
        "sort": "created_date_desc",
    }
    if start > 0:
        params["frm"] = start

    response = requests.get(URL, params=params, timeout=30)
    response.raise_for_status()

    ids = set()
    for hit in response.json()["hits"]["hits"]:
        ids.add(hit["_source"]["complaint_id"])
    return ids

page1 = get_page_ids(0)
page2 = get_page_ids(100)

print("Page 1:", len(page1))
print("Page 2:", len(page2))
print("In both:", len(page1 & page2))