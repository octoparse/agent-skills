# Search visibility

25 cloud templates capture search engine result pages. Use this guide when the user wants to inspect what a search engine returns for a brand, competitor, or keyword set.

**Scope: search results, not SEO metrics.** These templates capture what an engine displays for a query. Backlinks, domain authority, keyword volume, CPC, traffic estimates, and rank history require a dedicated SEO tool. When a user asks for those metrics, state the boundary plainly and point to an SEO platform instead of substituting SERP rows.

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Pick the search engine

Engine choice follows the target market. Naver leads in Korea and Yahoo holds significant share in Japan.

| Market | Engine and template |
|---|---|
| Global and most Western markets | Google (15) |
| Korea | Naver (1381), then Google |
| Japan | Yahoo! Japan (1734), then Google |
| France | Google, plus Qwant (1488) for public-sector context |
| Privacy-focused segments | DuckDuckGo (1040), Startpage (1479), Ecosia (1091) |
| China | Baidu (1469) |

## Templates

| id | Template | Engine | Market | Acct | Fields |
|---|---|---|---|---|---|
| 15 <!-- id:15 --> | Google Search Scraper | Google | global | FREE | 35 |
| 652 <!-- id:652 --> | Google SERP scraper (Top 5 results) | Google | global | FREE | 2 |
| 1901 <!-- id:1901 --> | Google AI Mode Scraper | Google | global | FREE | 7 |
| 2167 <!-- id:2167 --> | Google Image Scraper | Google | global | FREE | 9 |
| 1734 <!-- id:1734 --> | Yahoo! Japan Searching Scraper | Yahoo | Japan | FREE | 13 |
| 1381 <!-- id:1381 --> | Naver Search Scraper | Naver | Korea | FREE | 7 |
| 2032 <!-- id:2032 --> | RISS Academic Information Search Scraper | RISS | Korea | FREE | 15 |
| 1180 <!-- id:1180 --> | Yahoo Search Scraper | Yahoo | US/EN | FREE | 6 |
| 1181 <!-- id:1181 --> | Yahoo Recherche Scraper | Yahoo | France | FREE | 6 |
| 1194 <!-- id:1194 --> | Yahoo Spain Search Scraper | Yahoo | Spain | FREE | 6 |
| 1471 <!-- id:1471 --> | Bing Search Results Scraper | Bing | global | **STANDARD** | 5 |
| 1488 <!-- id:1488 --> | Qwant Scraper | Qwant | France | FREE | 6 |
| 1091 <!-- id:1091 --> | Ecosia Search Results Scraper | Ecosia | global | FREE | 6 |
| 1040 <!-- id:1040 --> | DuckDuckGo Scraper | DuckDuckGo | global | FREE | 5 |
| 1469 <!-- id:1469 --> | Baidu Scraper | Baidu | China | FREE | 5 |
| 1479 <!-- id:1479 --> | Startpage Scraper | Startpage | global | FREE | 4 |
| 1473 <!-- id:1473 --> | AOL Search Result Scraper | AOL | US | FREE | 4 |
| 1490 <!-- id:1490 --> | Dogpile Scraper | Dogpile | US | FREE | 5 |
| 1492 <!-- id:1492 --> | OneSearch Scraper | OneSearch | US | FREE | 4 |
| 1493 <!-- id:1493 --> | Search Engine Aggregator | multiple | global | **STANDARD** | 5 |
| 1747 <!-- id:1747 --> | Google News Scraper (by URL) | Google News | global | FREE | 8 |

## Field-depth differences

15 (`Google Search Scraper`) returns 35 fields, including position, sitelinks, ratings, snippet, displayed URL, and pagination state. Every other engine returns 4 to 13 fields (mostly title, URL, and description).

Consequences for cross-engine comparisons:
- Cross-engine analysis is limited to title, URL, and rough position. Rich snippets, ratings, and sitelinks exist only on Google.
- 652 returns 2 fields for the top 5 results only. Use it for a presence check, and use 15 for SERP analysis.
- 1493 (`Search Engine Aggregator`) queries multiple engines but returns 5 fields.

## Repeat capture

Octoparse does not provide a rank-tracking dashboard, but you can automate repeat SERP captures with cloud schedules via `update_scraper` on Standard plans and above (see `octoparse-task-manager`), or run manual captures on any plan:

    start_cloud_run(taskId="<taskId>")

Each run creates a new `lotNo` and draws on monthly rows (2,000 rows/month and 100 rows/run on Free; 10,000 rows/month on Basic; unlimited on Standard and above) or pay-per-result credits. Size the capture before setting a cadence: 20 keywords across 2 engines produces roughly 200 rows per capture.

## Do not

- Offer SEO metrics. No backlink, domain-authority, keyword-volume, CPC, or traffic template exists. Point the user to a dedicated SEO tool instead of calling SERP data SEO analysis.
- Use 652 as a full SERP scraper. It returns 2 fields and only the top 5 results.
- Compare rich snippets across engines. Only Google's template returns them.
- Treat a single run as a stable ranking. SERPs vary by personalization, location, and time.
- Assume Google is the right engine for Korea or Japan without asking.
- Use 2150 (`Google Search Email Finder`) here. It belongs in `lead-generation.md`.

## Report

Give the user which engines were captured, how many results per query came back, the field-depth difference between Google and other engines, the capture timestamp, and a clear statement of what the Template Gallery cannot answer if they asked for SEO metrics.
