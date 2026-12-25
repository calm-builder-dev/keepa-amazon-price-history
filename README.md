# Keepa Amazon Price History: Python and JavaScript examples

Get the Amazon price history that Keepa tracks for any product, as clean JSON or CSV. Start from a **search keyword, an ASIN, an Amazon link or a Keepa link**. No Keepa account or API key needed.

These examples use the **[Keepa Scraper on Apify](https://apify.com/calm_builder/keepa-scraper)**. It runs in the cloud, so there is nothing to host.

![Line chart of Amazon's own price for the Logitech G305 mouse from 2018 to 2026, falling from about 60 dollars to 26.99](price-history-chart.png)

*Made from one product's real output.*

**[Try it in your browser](https://apify.com/calm_builder/keepa-scraper)** · [Python](#python) · [JavaScript](#javascript) · [Sample output](#sample-output) · [FAQ](#faq)

## What you get for each product

- **Current prices:** Buy Box, Amazon, new, used, list price and more
- **Dated price history** for each price type, often going back years
- **Averages, lows and highs** over 30, 90, 180 and 365 days, plus the all-time low and high
- **Deal signals:** how far today's price is from its 30 and 90 day average, and whether it is the lowest in 90 days or ever
- **Rating, review count and number of offers**
- **Optional extras from the live Amazon page:** Best Sellers rank, purchases in the past month, product details and seller offers

## Quick start

1. Create a free [Apify account](https://console.apify.com/sign-up).
2. Copy your API token from [Settings → API & Integrations](https://console.apify.com/settings/integrations).
3. Save it as an environment variable named `APIFY_TOKEN`.

Prefer not to code? Open the [Actor page](https://apify.com/calm_builder/keepa-scraper), type a keyword and press Start.

### Python

```bash
pip install "apify-client>=3"
```

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("calm_builder/keepa-scraper").call(
    run_input={
        "searchQueries": ["wireless mouse"],
        "maxItemsPerSearch": 5,
        "marketplace": "us",
    }
)

for product in client.dataset(run.default_dataset_id).iterate_items():
    print(product["asin"], product["currentPrice"], product["priceVsAverage90Percent"])
```

### JavaScript

```bash
npm install apify-client
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor('calm_builder/keepa-scraper').call({
    searchQueries: ['wireless mouse'],
    maxItemsPerSearch: 5,
    marketplace: 'us',
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const p of items) console.log(p.asin, p.currentPrice, p.priceVsAverage90Percent);
```

## Ready-made examples

| File | What it does |
|---|---|
| [find_deals.py](examples/find_deals.py) | Searches a keyword and lists the products furthest below their 90-day average |
| [find_deals.mjs](examples/find_deals.mjs) | The same in JavaScript |
| [price_history_to_csv.py](examples/price_history_to_csv.py) | Saves the complete price history of any ASIN to a CSV file |

Output of `node find_deals.mjs "wireless mouse"` on 25 December 2026:

```text
 -24.2%  12.99 USD  B00ADBY98A  Logitech M317 Compact Ambidextrous 2.4 GHz Wireles  lowest in 90 days
 -20.7%  129.99 USD  B0G12HGHGM  Logitech G PRO X2 SUPERSTRIKE Wireless Gaming Mous  lowest in 90 days
  -6.7%  8.99 USD  B015NBTAOW  TECKNET Wireless Mouse, 2.4G Ergonomic Computer Mo  lowest in 90 days
  -5.7%  26.99 USD  B07CMS5Q6P  Logitech G305 Lightspeed Wireless Gaming Mouse, He  lowest in 90 days
  -4.5%  12.99 USD  B004YAVF8I  Logitech M185 Compact Ambidextrous 2.4 GHz Wireles  lowest in 90 days
```

## Sample output

One row per product. Shortened here:

```json
{
  "asin": "B07CMS5Q6P",
  "title": "Logitech G305 Lightspeed Wireless Gaming Mouse, Hero 12K Sensor - Black",
  "currency": "USD",
  "currentPrice": 26.99,
  "priceBasis": "buyBox",
  "priceVsAverage90Percent": -5.7,
  "isLowest90": true,
  "isLowestEver": false,
  "listPrice": 39.99,
  "rating": 4.6,
  "reviewCount": 41242,
  "priceStats": {
    "amazon": {
      "lowestEver": { "price": 22.49, "date": "2025-11-18T10:26:00Z" },
      "average90": 28.62
    }
  },
  "priceHistory": {
    "amazon": [
      { "date": "2026-11-19T08:07:00Z", "price": 27.51 },
      { "date": "2026-11-19T18:59:00Z", "price": 26.99 }
    ]
  }
}
```

Real files to look at: [product.json](sample-output/product.json) has every field for one product, with each history cut to its last 4 points. [products.csv](sample-output/products.csv) has 10 products with the main columns.

**Reading the history:** each price holds until the next date. A `null` price means offers ran out on that date.

## Main inputs

| Input | What it does |
|---|---|
| `searchQueries` | Keywords or Amazon search links |
| `identifiers` | ASINs, Amazon product links or Keepa links |
| `marketplace` | `us`, `uk`, `de`, `fr`, `it`, `es`, `nl`, `ca`, `mx`, `br`, `jp` or `in` |
| `maxItemsPerSearch` | How many products to take from each search |
| `historyDays` | Days of history to return. `0` returns all of it |
| `scrapeAmazonSignals` | Adds Best Sellers rank, monthly purchases and product details |
| `scrapeOffers` | Adds the current seller offers |

See [all inputs](https://apify.com/calm_builder/keepa-scraper/input-schema) on the Actor page.

## FAQ

**Do I need a Keepa subscription or API key?**
No. You only need an Apify account.

**How far back does the history go?**
As far as Keepa has tracked that product. The mouse in the chart goes back to May 2018. Set `historyDays` to `0` to get everything.

**Can I get the sales rank history?**
No. You can get today's Best Sellers rank with `scrapeAmazonSignals`, but not its history.

**Can I track prices every day?**
Yes. Save your input as a task on Apify and add a [schedule](https://docs.apify.com/platform/schedules).

**Can I use it with n8n, Make, Zapier or an AI assistant?**
Yes, through Apify's [integrations](https://docs.apify.com/platform/integrations) and [MCP server](https://docs.apify.com/platform/integrations/mcp).

**What does it cost?**
You pay per product saved. Current prices are on the [Actor page](https://apify.com/calm_builder/keepa-scraper/pricing).

## Help

Problem with the data or a missing field? [Open an issue on Apify](https://apify.com/calm_builder/keepa-scraper/issues/open). More tools: [Calm Builder on Apify](https://apify.com/calm_builder).

<sub>The example code is under the [MIT license](LICENSE). This project is independent and not affiliated with or endorsed by Keepa or Amazon. Please follow the laws and terms that apply to your use.</sub>
