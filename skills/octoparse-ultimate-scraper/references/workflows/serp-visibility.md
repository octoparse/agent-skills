# Search and GEO visibility

Cloud templates capture organic search engine result pages and Google AI search outputs (AI Overviews and AI Mode). Use this guide when the user wants to inspect what a search engine or AI answer displays for a brand, competitor, or prompt set.

**Scope: live SERP and AI answer visibility, not third-party SEO metrics.** These templates capture what an engine displays for a query or prompt. Backlinks, domain authority, keyword search volume, CPC, traffic estimates, and historical rank charts require a dedicated SEO tool. When a user asks for those metrics, state the boundary plainly and point to an SEO platform instead of substituting SERP rows.

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Pick organic SERP or GEO (AI search)

| The user wants | Template |
|---|---|
| Track brand mentions, citations, and competitor share in Google AI Overviews (GEO) | `1969` (`Google AI Overview Scraper`) |
| Capture answers and citations in Google AI Mode | `1901` (`Google AI Mode Scraper`) |
| Full organic Google SERP (35 fields: rank, snippets, sitelinks) | `15` (`Google Search Scraper`) |
| Fast top-5 Google presence check | `652` (`Google SERP scraper (Top 5 results)`) |
| Korea search visibility | `1381` (`Naver Search Scraper`), then `15` |
| Japan search visibility | `1734` (`Yahoo! Japan Searching Scraper`), then `15` |
| France public-sector or privacy engines | `1488` (`Qwant Scraper`), `1040` (`DuckDuckGo`), `1479` (`Startpage`), `1091` (`Ecosia`) |
| China search visibility | `1469` (`Baidu Scraper`) |

## GEO and AI search visibility

| id | Template | Engine | Pricing | Key capabilities |
|---|---|---|---|---|
| 1969 <!-- id:1969 --> | Google AI Overview Scraper | Google AI Overview | $3/1k (credits) | Accepts `prompts`, `target_brand`, `competitors`, `target_Market`, `brand_aliases`, and `official_domains`; outputs brand mention flags, rank, and cited URLs |
| 1901 <!-- id:1901 --> | Google AI Mode Scraper | Google AI Mode | $5/1k (credits) | Captures full Google AI Mode responses and citations per prompt |

Both `1969` and `1901` are priced at $2 per 1,000 rows or higher, so they draw from account credits rather than Free or Basic monthly rows. Confirm prompt count and estimated credit spend before launching large batches.

### Recipe: weekly GEO brand visibility monitor

**When:** The user wants to measure how often their brand and competitors appear or get cited in Google AI Overviews across a list of buyer prompts.

1. Fetch the live schema via `get_template(templateId=1969)`.
2. Run `1969` (`Google AI Overview Scraper`) with the prompt list, `target_brand`, `competitors`, `brand_aliases`, `official_domains`, and `target_Market`.
3. Optionally pair with `15` (`Google Search Scraper`) on the same prompts to compare organic rank against AI Overview citation share.
4. On Standard plans and above, attach a weekly cloud schedule via `octoparse-task-manager` (`update_scraper` with `state: "enabled"`).

## Organic search templates

| id | Template | Engine | Market | Pricing / Acct | Fields |
|---|---|---|---|---|---|
| 15 <!-- id:15 --> | Google Search Scraper | Google | global | $0.75/1k | 35 |
| 652 <!-- id:652 --> | Google SERP scraper (Top 5 results) | Google | global | FREE | 2 |
| 1370 <!-- id:1370 --> | Google News Scraper | Google News | global | $0.3/1k | n/a |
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
- Use 1714 or 2150 (`Google Search Email Finder`) here. They belong in `lead-generation.md`.

## Report

Give the user which engines were captured, how many results per query came back, the field-depth difference between Google and other engines, the capture timestamp, and a clear statement of what the Template Gallery cannot answer if they asked for SEO metrics.
