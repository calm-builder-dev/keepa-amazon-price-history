// Find products that are cheaper than usual on Amazon.
//
// npm install apify-client
// Set the APIFY_TOKEN environment variable, then: node find_deals.mjs "desk lamp"
import { ApifyClient } from 'apify-client';

const keyword = process.argv[2] ?? 'desk lamp';
const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor('calm_builder/keepa-scraper').call({
    searchQueries: [keyword],
    maxItemsPerSearch: 5,
    marketplace: 'us',
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();

// Products without a price or a 90-day average cannot be compared.
const compared = items
    .filter((p) => p.priceVsAverage90Percent != null)
    .sort((a, b) => a.priceVsAverage90Percent - b.priceVsAverage90Percent);

for (const p of compared) {
    const change = `${p.priceVsAverage90Percent.toFixed(1)}%`.padStart(7);
    const note = p.isLowest90 ? 'lowest in 90 days' : '';
    console.log(`${change}  ${p.currentPrice} ${p.currency}  ${p.asin}  ${p.title.slice(0, 50)}  ${note}`);
}
