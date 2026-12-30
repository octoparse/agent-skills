# Product and market research

Finding out what exists and what sells in a category: listings, search results, bestseller ranks, assortment, and price bands. Cloud listing templates cover Amazon, eBay, Walmart, Etsy, and regional marketplaces across 8 languages.

If the user already knows which products to watch, use `competitor-price-monitoring.md`. Market research uses listing pages; price monitoring uses detail pages.

For marketplaces outside the Template Gallery (including Temu, TikTok Shop, or regional stores), use Octoparse Cloud Agent (`create_agent_data_task` for a Quick Run snapshot, or `create_agent_scraper` for Build & Run recurring tracking; see `../cloud-agent.md`).

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Pick the discovery mode

| The user asks | Use |
|---|---|
| "what's selling in <category>" | a bestseller or ranking template |
| "what's available for <keyword>" | a keyword search template |
| "everything in <category page>" | a listing template by URL |

Bestseller templates answer demand questions. Keyword templates answer assortment and price-band questions. They are not interchangeable.

## Bestsellers and demand signals

| id | Template | Market | Acct |
|---|---|---|---|
| 2015 <!-- id:2015 --> | Amazon Best Sellers Scraper | global | FREE |
| 1061 <!-- id:1061 --> | Amazon Kindle Rankings Scraper | Japan | **STANDARD** |
| 2035 <!-- id:2035 --> | Hwahae Category Trending Ranking Scraper | Korea | FREE |

2015 (`Amazon Best Sellers Scraper`) is the default free choice for category demand across global Amazon marketplaces.

## Keyword and category search

### Amazon

1153 covers 21 marketplaces through a `site` picker and a dependent `confirm_your_site` field, and it is free. Read its `sourceTree` from `get_template(templateId=1153)` to resolve both levels in one call without an `input_required` round-trip. 2280 (`Amazon Search Scraper`) is an alternative global keyword template ($0.3/1k). Check 1153 and 2280 before reaching for a single-country template below.

| id | Template | Market | Pricing / Acct |
|---|---|---|---|
| 1153 <!-- id:1153 --> | Amazon Scraper | **21 marketplaces** | FREE |
| 2280 <!-- id:2280 --> | Amazon Search Scraper | global | $0.3/1k |
| 1117 <!-- id:1117 --> | Amazon Japan Product Scraper | Japan | **STANDARD** |
| 98 <!-- id:98 --> | Amazon Product Scraper | Germany | **STANDARD** |
| 112 <!-- id:112 --> | Amazon Product Listing Scraper | Spain | **STANDARD** |
| 114 <!-- id:114 --> | Amazon Product Listing Scraper | France | **STANDARD** |
| 186 <!-- id:186 --> | Amazon Product Listing Scraper | UK | **STANDARD** |
| 109 <!-- id:109 --> | Amazon Product Listing Scraper | India | **STANDARD** |

### Marketplaces and retailers by market

| id | Template | Market | Pricing / Acct |
|---|---|---|---|
| 2377 <!-- id:2377 --> | eBay Product Scraper | global | $0.5/1k |
| 319 <!-- id:319 --> | eBay Store Scraper | US/EN | $0.05/1k |
| 1063 <!-- id:1063 --> | eBay Listing Page Scraper (by keyword) | US/EN | FREE |
| 2320 <!-- id:2320 --> | Walmart Data Extractor | global | $1/1k |
| 2427 <!-- id:2427 --> | Etsy Product Scraper（by keywords） | global | $0.1/1k |
| 2354 <!-- id:2354 --> | Etsy Shop Products Scraper | US/EN | $0.27/1k |
| 804 <!-- id:804 --> | AliExpress Scraper | global | **STANDARD** |
| 1855 <!-- id:1855 --> | DHgate Listing Scraper | global | **STANDARD** |
| 822 <!-- id:822 --> | Shein Scraper (Product Listing by Keyword) | global | **STANDARD** |
| 1378 <!-- id:1378 --> | Google Shopping Price Monitor (by Keyword) | US/EN | **STANDARD** |
| 356 <!-- id:356 --> | Rakuten Product Listing Scraper | Japan | **STANDARD** |
| 1294 <!-- id:1294 --> | Yahoo Shopping Scraper | Japan | **STANDARD** |
| 101 <!-- id:101 --> | Yahoo Auctions Product Scraper | Japan | FREE |
| 1197 <!-- id:1197 --> | Mercari Product Listings Scraper | Japan | **STANDARD** |
| 559 <!-- id:559 --> | Buyma Product Listing Scraper | Japan | FREE |
| 2134 <!-- id:2134 --> | Monotaro Product Search Results Scraper | Japan | FREE |
| 913 <!-- id:913 --> | Otto Scraper (Produkt Liste) | Germany | **STANDARD** |
| 750 <!-- id:750 --> | Kleinanzeigen Scraper (Product Listing) | Germany | **STANDARD** |
| 1057 <!-- id:1057 --> | REWE Scraper (Lieferung) | Germany | FREE |
| 1609 <!-- id:1609 --> | Decathlon.fr Data Scraper | France | FREE |
| 2275 <!-- id:2275 --> | ManoMano Produit Listing Scraper | France | FREE |
| 1601 <!-- id:1601 --> | Vinted Data Scraper (by keywords) | France | FREE |
| 1928 <!-- id:1928 --> | Zalando.fr Product Scraper | France | FREE |
| 1477 <!-- id:1477 --> | Leroy Merlin Product Scraper | Italy | **STANDARD** |
| 1623 <!-- id:1623 --> | Mercadona Scraper | Spain | FREE |
| 1627 <!-- id:1627 --> | Carrefour Spain Listing Scraper | Spain | FREE |
| 1537 <!-- id:1537 --> | Wallapop Scraper (by Keywords) | Spain | **STANDARD** |
| 2272 <!-- id:2272 --> | MercadoLibre Listing Pages Scraper (by URL) | LatAm | FREE |
| 1104 <!-- id:1104 --> | Falabella Retails Listing Scraper (Keywords) | LatAm | FREE |
| 2107 <!-- id:2107 --> | Frávega Product Listing Scraper (Keyword) | Argentina | FREE |

### Korea

Korea is the deepest non-Japanese e-commerce market in the Template Gallery.

| id | Template | Acct |
|---|---|---|
| 1456 <!-- id:1456 --> | Gmarket Product List Scraper | FREE |
| 2180 <!-- id:2180 --> | SSG Product List Scraper | FREE |
| 2056 <!-- id:2056 --> | ZIGZAG Product Listing Crawler | FREE |
| 2038 <!-- id:2038 --> | 29cm Product Listing Crawler | FREE |
| 2074 <!-- id:2074 --> | Kurly product list scraper | FREE |
| 2181 <!-- id:2181 --> | Oasis Product List Scraper | FREE |
| 2041 <!-- id:2041 --> | WConcept Product Listing Crawler | FREE |
| 1478 <!-- id:1478 --> | Ali Express Product List Scraper (Korean) | **STANDARD** |

## Listing then detail

Listing templates return 5 to 13 fields (name, display price, URL) and omit stock, seller, variants, specs, and shipping, whereas detail templates return 20 to 47 fields.

Run the listing pass wide, filter to the products that matter, and pass only those product URLs into a detail template from `competitor-price-monitoring.md`. Running a detail pass across a full listing result wastes rows and credits.

## Do not

- Use a listing template when the user needs specs, stock, or seller data. Check field depth first; under roughly 10 fields means a listing template.
- Pick a single-country Amazon template before checking 1153, which is free and covers 21 marketplaces.
- Promise local currency. Scraping amazon.de returned USD because the cloud runner's location controlled currency.
- Treat bestseller rank as sales volume. Rank is ordinal; no template returns units sold.
- Treat keyword search results as an exhaustive catalogue. Search returns a ranked slice for that query.
- Force an unrelated template onto an uncovered marketplace (such as Temu or TikTok Shop). Use Octoparse Cloud Agent (`../cloud-agent.md`) instead.

## Report

Give the user the product count, which fields the listing pass includes, and note that a detail pass is needed for stock, seller, or specs. State plainly that search results are a ranked slice, not the full catalogue.
