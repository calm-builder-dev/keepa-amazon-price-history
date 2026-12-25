"""Find products that are cheaper than usual on Amazon.

pip install "apify-client>=3"
Set the APIFY_TOKEN environment variable, then: python find_deals.py "desk lamp"
"""
import os
import sys

from apify_client import ApifyClient

keyword = sys.argv[1] if len(sys.argv) > 1 else "desk lamp"
client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("calm_builder/keepa-scraper").call(
    run_input={
        "searchQueries": [keyword],
        "maxItemsPerSearch": 5,
        "marketplace": "us",
    }
)
products = client.dataset(run.default_dataset_id).list_items().items

# Products without a price or a 90-day average cannot be compared.
compared = [p for p in products if p.get("priceVsAverage90Percent") is not None]
compared.sort(key=lambda p: p["priceVsAverage90Percent"])

for p in compared:
    note = "lowest in 90 days" if p.get("isLowest90") else ""
    print(
        f"{p['priceVsAverage90Percent']:+6.1f}%  "
        f"{p['currentPrice']:>8.2f} {p['currency']}  "
        f"{p['asin']}  {p['title'][:50]}  {note}"
    )
