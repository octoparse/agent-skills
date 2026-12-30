# Competitor and price monitoring

Watching products the user already tracks: price, stock, ratings, and seller. Cloud detail templates cover major global and regional marketplaces.

If the user wants to discover what sells in a category instead, use `product-market-research.md`. Price monitoring uses detail pages; market research uses listing pages.

For marketplaces outside the Template Gallery (including Temu, TikTok Shop, or regional stores), use Octoparse Cloud Agent (`create_agent_scraper` for Build & Run recurring tracking, or `create_agent_data_task` for a Quick Run one-off check; see `../cloud-agent.md`).

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Establish the input key

Detail templates require product identifiers, and the accepted form varies. Ask which input the user has before picking a template:

| They have | Look for |
|---|---|
| ASINs | an ASIN template such as 355 (JP) or 99 (DE) |
| Product URLs | a "by URL" detail template |
| Search keywords | a keyword-driven template such as 2377 (eBay) or 2280 (Amazon), or run a listing pass first |

If the user has only a category or brand, run a listing template from `product-market-research.md` first, then pass its product URLs into a detail template.

## Step 2. Match the marketplace

Most older Amazon templates target a single country domain and will not scrape another.

| id | Template | Market | Acct | Fields |
|---|---|---|---|---|
| 2218 <!-- id:2218 --> | Amazon Details Scraper | global | **STANDARD** | 47 |
| 97 <!-- id:97 --> | Amazon Product Scraper (US) | US | **STANDARD** | 31 |
| 201 <!-- id:201 --> | Amazon Japan Product Details Scraper | Japan | FREE | 29 |
| 355 <!-- id:355 --> | Amazon Japan Product Scraper by Asin | Japan | **STANDARD** | 21 |
| 99 <!-- id:99 --> | Amazon Details ASIN Scraper | Germany | **STANDARD** | 20 |
| 113 <!-- id:113 --> | Amazon Product Details Scraper | Spain | **STANDARD** | 20 |
| 117 <!-- id:117 --> | Amazon Product Details Scraper | France | FREE | 18 |
| 444 <!-- id:444 --> | Amazon Product Detail Scraper | Mexico | **STANDARD** | 16 |
| 1153 <!-- id:1153 --> | Amazon Scraper | US/EN | FREE | 25 |

2218 is the default when the country is not fixed because it spans 22 marketplaces in one template. Use a single-country template when the user needs local storefront fields.

**A country template does not guarantee local currency.** Scraping amazon.de returned USD prices because the cloud runner's location controlled currency and shipping. If local currency matters, pick a template with a postal-code or zip field (99 for Germany, 97 for the US) and set it, or offer Cloud Agent with a geo-proxy (only after explicit user consent for extra proxy traffic credit charges; see `../cloud-agent.md`). Otherwise state that prices may need conversion.

The ASIN variants (355, 99) cost less per line than URL-based detail templates. Prefer them when the user already has ASINs.

### Other marketplaces

| id | Template | Market | Pricing / Acct |
|---|---|---|---|
| 2377 <!-- id:2377 --> | eBay Product Scraper | global | $0.5/1k (30 fields) |
| 319 <!-- id:319 --> | eBay Store Scraper | US/EN | $0.05/1k |
| 2320 <!-- id:2320 --> | Walmart Data Extractor | global | $1/1k |
| 2427 <!-- id:2427 --> | Etsy Product Scraper（by keywords） | global | $0.1/1k |
| 2354 <!-- id:2354 --> | Etsy Shop Products Scraper | US/EN | $0.27/1k |
| 1377 <!-- id:1377 --> | Google Shopping Price Monitor (by URL) | US/EN | **STANDARD** |
| 1410 <!-- id:1410 --> | Google Shopping Product Scraper | US/EN | **STANDARD** |
| 1058 <!-- id:1058 --> | Target Product Details Scraper | US | FREE |
| 1077 <!-- id:1077 --> | Costco Product Details Scraper | US | FREE |
| 315 <!-- id:315 --> | Etsy Scraper | global | **STANDARD** |
| 804 <!-- id:804 --> | AliExpress Scraper | global | **STANDARD** |
| 1618 <!-- id:1618 --> | Otto Scraper (Produkt Details) | Germany | **STANDARD** |
| 751 <!-- id:751 --> | Kleinanzeigen Scraper (Product Details) | Germany | **STANDARD** |
| 1094 <!-- id:1094 --> | Rossmann Online Data Scraper | Germany | FREE |
| 1404 <!-- id:1404 --> | Mercari Product Details (Cloud Only) | Japan | **STANDARD** |
| 632 <!-- id:632 --> | Mercari Product Details Scraping by URL | Japan | FREE |
| 1109 <!-- id:1109 --> | Falabella Retail Details Scraper | LatAm | FREE |
| 1709 <!-- id:1709 --> | Home Depot México Details Scraper | Mexico | FREE |
| 1621 <!-- id:1621 --> | AutoScout24 Scraper | Italy | FREE |
| 2274 <!-- id:2274 --> | ManoMano Produit Details Scraper | France | FREE |
| 1556 <!-- id:1556 --> | Leboncoin Data Scraper | France | FREE |
| 1952 <!-- id:1952 --> | Vinted Advanced Scraper (by URL) | France | **STANDARD** |
| 2093 <!-- id:2093 --> | Auction Product Info Scraper | Korea | FREE |
| 2148 <!-- id:2148 --> | Gmarket product information scraper | Korea | FREE |

2377 (`eBay Product Scraper`) replaces older per-country eBay detail templates with a single global template covering price, stock, sold count, and seller details across 30 fields. Use 319 (`eBay Store Scraper`) when monitoring a competitor's full storefront.

Korea has 13 e-commerce templates, making e-commerce its strongest area in the Template Gallery.

## End-to-end recipe: weekly competitor price watch

**When:** The user has a list of competitor ASINs or product URLs and wants recurring price and stock snapshots.

1. Match the marketplace and input key (for example `99` for Amazon DE ASINs, `2218` for multi-country Amazon, `2377` for eBay, or `2320` for Walmart).
2. Fetch the live schema via `get_template(templateId=...)` and run a small test pass on 3 to 5 items first to verify currency, stock fields, and row cost.
3. Run the full watchlist with a descriptive `taskName`.
4. On Standard plans and above, call `get_scraper(taskId)` to read `timeZoneOffset`, then attach a recurring schedule via `octoparse-task-manager` (`update_scraper` with `state: "enabled"`).

## Step 3. Scheduled and repeat runs

Octoparse MCP supports cloud schedules via `update_scraper` (see `octoparse-task-manager`), as well as manual re-runs:

    start_cloud_run(taskId="<taskId>")

Scheduled cloud runs require a **Standard plan or higher** (not available on Free or Basic). On Free and Basic ($19/month), repeat monitoring uses manual `start_cloud_run` calls and counts toward monthly rows (2,000 rows/month and 100 rows/run on Free; 10,000 rows/month on Basic), while pay-per-result templates at $2 per 1,000 rows or higher charge from credits. Size the run in rows and credits before committing to a cadence.

New schedule rules in `update_scraper` start disabled until you pass `state: "enabled"`, and `times` run in the account time zone (`timeZoneOffset` from `get_scraper`).

Re-running preserves prior lots. Each run creates a new `lotNo`, `list_cloud_runs(taskId)` lists the run history, and `list_tasks(keyword=...)` finds the scraper by `taskName`. Use a stable, descriptive `taskName`.

## Do not

- Assume every Amazon template is single-country. 2218 and 2280 span 22 marketplaces, and 1153 covers 21 via a `site` picker. Check `sourceTree` before duplicating work across country templates.
- Promise local currency from a country template. Scraping amazon.de returned USD.
- Use a listing template to monitor prices. Listing pages omit stock, seller, variant, and shipping fields.
- Promise price history from a single run. Each run captures prices at collection time only.
- Force an unrelated template onto an uncovered marketplace (such as Temu, TikTok Shop, or a niche storefront). Route to Octoparse Cloud Agent (`../cloud-agent.md`) instead.
- Promise scheduled cloud runs on Free or Basic, or enable a high-frequency schedule without checking row and credit spend.
- Ignore the `STANDARD` gate on 2218, 97, 355, 99, 113, 1377, 1410, 315, and 804.

## Report

Give the user the chosen template or Cloud Agent scraper, the required input key (ASIN, URL, or keyword), the fields returned, the per-run row and credit estimate, and the recurring schedule (Standard+) or manual re-run cadence.
