"""Save the full Amazon price history of products to a CSV file.

pip install "apify-client>=3"
Set the APIFY_TOKEN environment variable, then: python price_history_to_csv.py B07CMS5Q6P
"""
import csv
import os
import sys

from apify_client import ApifyClient

asins = sys.argv[1:] or ["B07CMS5Q6P"]
client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("calm_builder/keepa-scraper").call(
    run_input={
        "identifiers": asins,
        "marketplace": "us",
        "historyDays": 0,  # 0 = the complete history
    }
)

with open("price_history.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["asin", "price_type", "date", "price", "currency"])
    for product in client.dataset(run.default_dataset_id).iterate_items():
        for price_type, points in (product.get("priceHistory") or {}).items():
            for point in points:
                # An empty price means offers ran out on that date.
                writer.writerow([product["asin"], price_type, point["date"], point["price"], product["currency"]])

print("Saved price_history.csv")
