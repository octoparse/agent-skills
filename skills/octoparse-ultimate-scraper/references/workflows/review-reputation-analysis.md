# Reviews and reputation

Cloud templates collect review and comment text across local business, e-commerce, travel, app stores, social platforms, and employer sites. They sit across five category tags (Reviews, E-Commerce, Travel, Maps, Directories), so select by where the reviews live rather than by tag.

For platforms outside the Template Gallery (such as Temu, TikTok Shop, or niche review sites), use Octoparse Cloud Agent (`create_agent_data_task` for Quick Run, or `create_agent_scraper` for Build & Run; see `../cloud-agent.md`).

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Where do the reviews live?

| The user cares about | Section |
|---|---|
| A local business, restaurant, clinic, or shop | [Local business](#local-business) |
| A product they sell or compete with | [Marketplace](#marketplace) |
| A hotel, rental, or destination | [Travel](#travel) |
| An app | [Apps](#apps) |
| Public unprompted conversation | [Social and forums](#social-and-forums) |
| Employer brand | [Employer](#employer) |

Most reputation work spans two sources, such as Google Maps and TripAdvisor for a restaurant chain, or Amazon and Trustpilot for a DTC brand.

## Local business

| id | Template | Market | Acct |
|---|---|---|---|
| 941 <!-- id:941 --> | Google Maps Reviews Scraper | global | **STANDARD** |
| 990 <!-- id:990 --> | Google Maps Reviews Scraper Lite | global | FREE |
| 1150 <!-- id:1150 --> | Google Maps Reviews Scraper (by Reviewer) | global | FREE |
| 1419 <!-- id:1419 --> | Kakao Map Review Scraper | Korea | FREE |
| 1679 <!-- id:1679 --> | Golocal Reviews Scraper | Germany | FREE |
| 2209 <!-- id:2209 --> | Trustpilot Reviews Scraper (Cloud) | global | FREE |

Check 990 before 941. The Lite version is free and returns 21 fields versus 941's 16. Use 941 only if the user hits a limit in Lite. On 941, page count is an approximate volume control (1 page is roughly 10 reviews) and requires valid Google Maps place detail URLs rather than search keywords.

1150 collects all reviews written by one reviewer, which helps investigate suspected review fraud.

Reviews run downstream of discovery. If the user does not have Google Maps place URLs yet, run a discovery template from `lead-generation.md` first and pass its `Page_URL` values in.

## Marketplace

Amazon review templates cover Amazon US, 20 global marketplaces, and country-specific storefronts, returning rich review text, ratings, verified-purchase flags, and dates.

| id | Template | Market | Pricing / Acct |
|---|---|---|---|
| 344 <!-- id:344 --> | Amazon Reviews Scraper (US) | US | $3/1k (credits) |
| 2273 <!-- id:2273 --> | Amazon Reviews Scraper (20 Marketplaces) | 20 marketplaces | $0.6/1k |
| 764 <!-- id:764 --> | Amazon Review Scraper | Germany | **STANDARD** |
| 2066 <!-- id:2066 --> | Amazon Reviews Scraper | Italy | FREE |
| 732 <!-- id:732 --> | Amazon Review Scraper | France | FREE |
| 2039 <!-- id:2039 --> | Amazon Review Scraper | UK | FREE |
| 1203 <!-- id:1203 --> | Amazon Review Details Scraper | Japan | **STANDARD** |
| 931 <!-- id:931 --> | Best Buy Reviews Scraper | US | FREE |
| 1670 <!-- id:1670 --> | Musinsa Review Scraper | Korea | FREE |
| 2251 <!-- id:2251 --> | Vinted Avis Scraper | France | FREE |
| 37 <!-- id:37 --> | Rakuten Product Review Scraper | Japan | FREE |
| 38 <!-- id:38 --> | Yahoo Shopping Review Scraper (by URL) | Japan | FREE |

For amazon.com reviews, use `344` (`Amazon Reviews Scraper (US)`, takes `aSINs`, returns full `Review_title`, `Review_content`, `Review_rating`, `Is_verified`, and `Vine_Tag`; $3/1k charges from account credits) or `2273` (`Amazon Reviews Scraper (20 Marketplaces)` at $0.6/1k for multi-country or lower-cost runs). Always inspect `get_template` to see which optional filter fields have `apiEnabled: false` and omit them from `parameters`.

## Travel

| id | Template | Market | Acct |
|---|---|---|---|
| 793 <!-- id:793 --> | TripAdvisor Hotel Reviews Scraper | global | **STANDARD** |
| 1006 <!-- id:1006 --> | Tripadvisor Review Scraper | Germany | **STANDARD** |
| 1014 <!-- id:1014 --> | Booking.com Reviews Scraper | Japan | FREE |
| 1994 <!-- id:1994 --> | Airbnb EN Review Details Scraper | global | FREE |
| 2204 <!-- id:2204 --> | Airbnb Japan Review Details Scraper | Japan | **STANDARD** |
| 1598 <!-- id:1598 --> | Yeogi Hotel Review Scraper | Korea | **STANDARD** |
| 1705 <!-- id:1705 --> | Google Hotel Scraper (by URLs) | global | FREE |

1006 costs roughly three times 793 per line for the same platform. Use 793 unless German-locale review text is specifically needed.

## Apps

| id | Template | Market | Acct |
|---|---|---|---|
| 1141 <!-- id:1141 --> | App Store Reviews Scraper | global | **STANDARD** |
| 68 <!-- id:68 --> | Google Play Review Scraper | global | **STANDARD** |

Both are free per line and carry a `STANDARD` plan gate.

## Social and forums

| id | Template | Market | Pricing / Acct |
|---|---|---|---|
| 1957 <!-- id:1957 --> | Reddit Post & Comments Scraper | global | **STANDARD** |
| 2037 <!-- id:2037 --> | Reddit Subreddit Scraper | global | FREE |
| 208 <!-- id:208 --> | Twitter (X) Comments Scraper | global | FREE |
| 802 <!-- id:802 --> | TikTok Video Details & Comments Scraper | global | **STANDARD** |
| 2403 <!-- id:2403 --> | YouTube Details & Comments Scraper | global | $0.6/1k |
| 265 <!-- id:265 --> | YouTube Comments & Replies Scraper | global | **STANDARD** |
| 252 <!-- id:252 --> | YouTube Details & Comments Scraper | global | FREE |
| 1814 <!-- id:1814 --> | YouTube Comments Scraper (Short Video) | global | FREE |
| 1116 <!-- id:1116 --> | Yahoo News Comments Scraper | Japan | **STANDARD** |
| 1873 <!-- id:1873 --> | Allociné Cinéma Critiques Scraper | France | FREE |
| 1516 <!-- id:1516 --> | IMDb Review Scraper | global | FREE |
| 723 <!-- id:723 --> | Goodreads Comments Scraper | global | FREE |

Use this guide when the user already knows which posts or videos to read; use `social-listening.md` when they need to discover mentions first.

## Employer

| id | Template | Market | Acct |
|---|---|---|---|
| 926 <!-- id:926 --> | Openwork Job Reviews Scraper (Cloud only) | Japan | **STANDARD** |
| 983 <!-- id:983 --> | Kununu.com Leads Scraper | Germany | FREE |

Only Japan and Germany have preset employer-review templates (Glassdoor has a job-posting template `2307`, see `talent-recruitment.md`, not an employer-reviews template). State that plainly and offer Octoparse Cloud Agent if the user wants to target a public employer-review page.

## End-to-end recipe: multi-channel product or brand reputation audit

**When:** The user wants to compare customer complaints and praise across Amazon, Trustpilot, Google Maps, or YouTube.

1. Collect identifiers first if needed (ASINs from `product-market-research.md`, Google Maps `Page_URL` from `lead-generation.md`).
2. Run the matching review templates in parallel or sequence (for example `344` or `2273` for Amazon reviews, `2209` for Trustpilot, `990` for Google Maps, `2403` for YouTube comments).
3. Export rows via `get_data` and run sentiment, theme clustering, and complaint-frequency summaries in chat after export.

## Do not

- Promise sentiment scoring. Every template returns review text and ratings; sentiment analysis happens after export.
- Run a review template as the first step without URLs or product IDs. Discovery comes first.
- Force an unrelated template onto an uncovered review site (such as Temu, TikTok Shop, or Glassdoor company reviews). State the template gap plainly and offer Octoparse Cloud Agent instead.
- Claim collected reviews are complete history. Most platforms cap review pagination, so runs return a recent slice.

## Report

Give the user which platforms have template coverage and which do not, the collected review count versus the platform's displayed total, and state that sentiment analysis happens after export. When a requested platform has no preset template (Glassdoor employer reviews, Temu, TikTok Shop), state that directly and offer Cloud Agent as the custom cloud option.
