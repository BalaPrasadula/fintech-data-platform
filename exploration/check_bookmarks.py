import requests

URL = "https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/"

params = {
    "date_received_min": "2026-11-02",
    "date_received_max": "2026-11-02",
    "product": ["Credit card"],
    "size": 100,
    "sort": "created_date_desc",
}

response = requests.get(URL, params=params, timeout=30)
response.raise_for_status()
data = response.json()

print(data["_meta"]["break_points"])

page1 = data["hits"]["hits"]

bookmark = data["_meta"]["break_points"]["2"]
params["frm"] = 100
params["search_after"] = f"{bookmark[0]}_{bookmark[1]}"

response2 = requests.get(URL, params=params, timeout=30)
response2.raise_for_status()
page2 = response2.json()["hits"]["hits"]

print("Page 1 first:", page1[0]["_source"]["complaint_id"])
print("Page 1 last: ", page1[-1]["_source"]["complaint_id"])
print("Page 2 first:", page2[0]["_source"]["complaint_id"])