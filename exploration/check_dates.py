import requests

URL = "https://www.consumerfinance.gov/data-research/consumer-complaints/search/api/v1/"

def count_complaints(start, end):
    params = {
        "date_received_min": start,
        "date_received_max": end,
        "size": 1,
    }
    response = requests.get(URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()["hits"]["total"]["value"]

print("Nov 2 to Nov 2:", count_complaints("2026-11-02", "2026-11-02"))
print("Nov 3 to Nov 3:", count_complaints("2026-11-03", "2026-11-03"))
print("Nov 2 to Nov 3:", count_complaints("2026-11-02", "2026-11-03"))