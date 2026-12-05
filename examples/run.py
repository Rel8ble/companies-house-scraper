"""Run the Companies House Scraper on Apify and save the rows to companies-house-scraper.json / .csv.

pip install apify-client
Set APIFY_TOKEN in your environment (Apify console > Settings > Integrations).
"""
import csv
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ.get("APIFY_TOKEN", "<YOUR_APIFY_TOKEN>"))

run_input = {
    "incorporatedInLastDays": 7,
    "maxResults": 0
}

run = client.actor("rel8ble/companies-house-scraper").call(run_input=run_input)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"{len(items)} rows")

with open("companies-house-scraper.json", "w", encoding="utf-8") as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

if items:
    fields = sorted({k for row in items for k, v in row.items() if not isinstance(v, (dict, list))})
    with open("companies-house-scraper.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(items)

for row in items[:5]:
    print(row.get("companyNumber"), row.get("companyName"), row.get("status"))
