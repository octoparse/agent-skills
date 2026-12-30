# Template index

Flat lookup of live, cloud-capable templates by platform. Every id carries an `<!-- id:N -->` marker verified by `scripts/build_catalog.py validate` against `data/catalog.json` (666 active cloud templates as of 2026-12-30).

Always fetch the live schema, slug (`templateName`), `sourceTree`, and `pricing` via `get_template(templateId=...)` before calling `create_template_scraper`.

If a platform is not listed here (or needs custom fields or navigation), check `search_templates`, then route to `references/cloud-agent.md` (Quick Run for one-off data, Build & Run for a reusable scraper).

## Google Maps

| id | Template | Best for |
|---|---|---|
| 686 <!-- id:686 --> | Google Maps Leads Scraper | Primary default; multi-keyword or search URLs, 58 fields, $0.4/1k |
| 1577 <!-- id:1577 --> | Google Maps Scraper | Grid-split single-location coverage (higher per-line rate) |
| 1576 <!-- id:1576 --> | Google Maps Email Finder | One-step business discovery plus email extraction |
| 1074 <!-- id:1074 --> | Google Maps Listings Scraper (by URLs) | When you already have Google Maps URLs |
| 1859 <!-- id:1859 --> | Google Maps Listing and Details Page Scraper (Cloud) | Listing and detail pass in one cloud run |
| 459 <!-- id:459 --> | Google Maps Store Listing Scraper (Japan) | Japan local businesses |
| 990 <!-- id:990 --> | Google Maps Reviews Scraper Lite | Default for place reviews (richer and cheaper than 941) |
| 941 <!-- id:941 --> | Google Maps Reviews Scraper | Place reviews when Lite hits a limit |
| 1150 <!-- id:1150 --> | Google Maps Reviews Scraper (by Reviewer) | All reviews posted by one reviewer |

## Google Search, AI Overview, and News

| id | Template | Best for |
|---|---|---|
| 15 <!-- id:15 --> | Google Search Scraper | Full Google SERP (35 fields: position, snippets, sitelinks) |
| 1969 <!-- id:1969 --> | Google AI Overview Scraper | GEO brand mention, rank, and citation tracking in AI Overviews |
| 1901 <!-- id:1901 --> | Google AI Mode Scraper | GEO visibility tracking in Google AI Mode |
| 652 <!-- id:652 --> | Google SERP scraper (Top 5 results) | Fast top-5 presence checks |
| 1714 <!-- id:1714 --> | Google Search Email Finder | Primary default for B2B search plus contact emails |
| 2150 <!-- id:2150 --> | Google Search Email Finder (Premium) | Alternative B2B search plus contact extraction |
| 1370 <!-- id:1370 --> | Google News Scraper | News monitoring by keyword |
| 1378 <!-- id:1378 --> | Google Shopping Price Monitor (by Keyword) | Shopping search and prices |
| 1410 <!-- id:1410 --> | Google Shopping Product Scraper | Shopping product details |
| 1550 <!-- id:1550 --> | Google Hotel Scraper | Global hotel rate aggregation (free) |
| 1705 <!-- id:1705 --> | Google Hotel Scraper (by URLs) | Specific hotel URLs (free) |

## Content, articles, and RAG crawling

| id | Template | Best for |
|---|---|---|
| 2113 <!-- id:2113 --> | Universal Content Scraper | Free site crawler outputting clean Markdown, JSON, CSV, or TXT with depth and glob exclusions |
| 1409 <!-- id:1409 --> | Smart Article Scraper | Free article extractor with sitemap discovery, date filters, word minimums, and browser mode |
| 1386 <!-- id:1386 --> | Contact Details Scraper | Free website crawler extracting emails, phones, and social links (31 fields) |
| 2075 <!-- id:2075 --> | Social Media Finder | Social profile links from names or sites |

## Amazon

| id | Template | Best for |
|---|---|---|
| 1153 <!-- id:1153 --> | Amazon Scraper | 21 marketplaces via `site` picker; default for keyword search |
| 2280 <!-- id:2280 --> | Amazon Search Scraper | Global keyword search results |
| 2218 <!-- id:2218 --> | Amazon Details Scraper | Product details across 22 marketplaces (47 fields) |
| 97 <!-- id:97 --> | Amazon Product Scraper (for US) | US storefront details with zip support |
| 1117 <!-- id:1117 --> | Amazon Japan Product Scraper | Japan product search and listings |
| 201 <!-- id:201 --> | Amazon Japan Product Details Scraper | Japan product details (free) |
| 355 <!-- id:355 --> | Amazon Japan Product Scraper by Asin | Japan product details by ASIN |
| 99 <!-- id:99 --> | Amazon Details ASIN Scraper | Germany product details by ASIN |
| 98 <!-- id:98 --> | Amazon Product Scraper | Germany keyword listings |
| 113 <!-- id:113 --> | Amazon Product Details Scraper (for Spain) | Spain product details |
| 117 <!-- id:117 --> | Amazon Product Details Scraper | France product details (free) |
| 2015 <!-- id:2015 --> | Amazon Best Sellers Scraper | Category bestseller rankings (free) |
| 344 <!-- id:344 --> | Amazon Reviews Scraper (US) | Full US amazon.com review text, ratings, verified tags by ASIN |
| 2273 <!-- id:2273 --> | Amazon Reviews Scraper (20 Marketplaces) | Multi-country Amazon review text |
| 1203 <!-- id:1203 --> | Amazon Reviews Scraper (JP) | Japan Amazon reviews |
| 764 <!-- id:764 --> | Amazon Review Scraper | Germany Amazon reviews |
| 732 <!-- id:732 --> | Amazon Review Scraper | France Amazon reviews |
| 2039 <!-- id:2039 --> | Amazon Reviews Scraper (UK) | UK Amazon reviews |

## Other e-commerce marketplaces

| id | Template | Best for |
|---|---|---|
| 2377 <!-- id:2377 --> | eBay Product Scraper | Global eBay product details (30 fields: price, stock, sold, seller) |
| 319 <!-- id:319 --> | eBay Store Scraper | Full eBay store inventory |
| 1063 <!-- id:1063 --> | eBay Listing Scraper | eBay keyword search listings |
| 2320 <!-- id:2320 --> | Walmart Data Extractor | Global Walmart product extraction |
| 804 <!-- id:804 --> | AliExpress Scraper | AliExpress product search and details |
| 822 <!-- id:822 --> | Shein Scraper (Product Listing by Keyword) | Shein keyword product listings |
| 2427 <!-- id:2427 --> | Etsy Product Scraper（by keywords） | Global Etsy keyword listings |
| 2354 <!-- id:2354 --> | Etsy Shop Products Scraper | Full Etsy shop catalog |
| 315 <!-- id:315 --> | Etsy Scraper | General Etsy product scraping |
| 2272 <!-- id:2272 --> | MercadoLibre Listing Pages Scraper (by URL) | LatAm MercadoLibre listings |
| 1456 <!-- id:1456 --> | Gmarket Product List Scraper | Korea Gmarket listings |
| 2180 <!-- id:2180 --> | SSG Product List Scraper | Korea SSG listings |
| 2056 <!-- id:2056 --> | ZIGZAG Product Listing Crawler | Korea fashion listings |

## YouTube

| id | Template | Best for |
|---|---|---|
| 10 <!-- id:10 --> | YouTube Video List Scraper | Free video list from channels or pages |
| 2411 <!-- id:2411 --> | YouTube Search Scraper | Global YouTube keyword search |
| 2408 <!-- id:2408 --> | YouTube Shorts Scraper | Global YouTube Shorts metadata |
| 1440 <!-- id:1440 --> | YouTube Transcript Scraper | Spoken video transcripts |
| 1813 <!-- id:1813 --> | YouTube Channel Scraper (Free) | Free channel metadata |
| 262 <!-- id:262 --> | YouTube Channel Scraper | Deep channel metadata (40 fields) |
| 252 <!-- id:252 --> | YouTube Details & Comments Scraper (Free) | Free video details and comments |
| 2403 <!-- id:2403 --> | YouTube Details & Comments Scraper | Full video details and comment threads |
| 1814 <!-- id:1814 --> | YouTube Comments Scraper (Short Video) | Shorts comments (free) |
| 1494 <!-- id:1494 --> | YouTube Community Scraper | Channel community tab posts (free) |

## TikTok

| id | Template | Best for |
|---|---|---|
| 2106 <!-- id:2106 --> | TikTok Profile Scraper | Creator profile stats and video list |
| 1996 <!-- id:1996 --> | TikTok Video Details Scraper | Individual video details and metrics |
| 802 <!-- id:802 --> | TikTok Video Details & Comments Scraper | Video details and comments in one pass |
| 799 <!-- id:799 --> | TikTok Search Scraper (No Login Required) | Keyword and hashtag discovery without login |

## X (Twitter), Reddit, Pinterest, and Xiaohongshu

| id | Template | Best for |
|---|---|---|
| 263 <!-- id:263 --> | Twitter Scraper (by Account URL) | Competitor or creator account timeline |
| 208 <!-- id:208 --> | Twitter (X) Comments Scraper | Replies and comments on specific tweets |
| 288 <!-- id:288 --> | Twitter Advanced Search Scraper | Keyword and operator search on X |
| 2146 <!-- id:2146 --> | Twitter People Search Scraper | Account discovery by keyword |
| 2067 <!-- id:2067 --> | Reddit Search Scraper | Keyword search across Reddit |
| 2037 <!-- id:2037 --> | Reddit Subreddit Scraper | Posts from specific subreddits |
| 1957 <!-- id:1957 --> | Reddit Post & Comments Scraper | Full comment trees for target posts |
| 2494 <!-- id:2494 --> | Reddit User Scraper | Post and comment history for a user |
| 2434 <!-- id:2434 --> | Pinterest Trends Scraper | Trending keywords and topics on Pinterest (free) |
| 2349 <!-- id:2349 --> | Pinterest Search Scraper | Pin discovery by keyword |
| 1779 <!-- id:1779 --> | Xiaohongshu Post Details Scraper | Post details and engagement (free) |
| 1783 <!-- id:1783 --> | Xiaohongshu Search Result Scraper (by keyword) | Keyword search on Xiaohongshu (free) |

## LinkedIn and jobs

| id | Template | Best for |
|---|---|---|
| 1542 <!-- id:1542 --> | 🔥 LinkedIn Job Scraper (No Login Required) | Global LinkedIn job postings without login (look up by id) |
| 1746 <!-- id:1746 --> | LinkedIn Job Scraper (Login Required) | LinkedIn jobs with session (look up by id) |
| 1626 <!-- id:1626 --> | LinkedIn Job Details Page Scraper | Full job descriptions (look up by id) |
| 2006 <!-- id:2006 --> | LinkedIn Company Profile Scraper | Company profiles (look up by id; slug is `aaaaaaaaa`) |
| 1773 <!-- id:1773 --> | LinkedIn Posts Scraper | Public LinkedIn posts (look up by id) |
| 1107 <!-- id:1107 --> | 🔥 Indeed Job Scraper | Global Indeed job postings |
| 531 <!-- id:531 --> | JP Indeed Job Listing Scraper by keywords | Japan Indeed job listings |
| 2307 <!-- id:2307 --> | Glassdoor Job Scraper | Global Glassdoor job postings |
| 1291 <!-- id:1291 --> | Hello Work Job Listings Scraper (Cloud Only) | Japan public employment listings (59 fields) |
| 1951 <!-- id:1951 --> | Stepstone Listing Scraper nach URLs | Germany Stepstone listings (free) |
| 1632 <!-- id:1632 --> | Francetravail Détails Scraper | France public employment postings (free) |

## Reviews, travel, and real estate

| id | Template | Best for |
|---|---|---|
| 2209 <!-- id:2209 --> | Trustpilot Reviews Scraper (Cloud) | Brand and SaaS reviews |
| 793 <!-- id:793 --> | TripAdvisor Hotel Reviews Scraper | Global hotel reviews |
| 68 <!-- id:68 --> | Google Play Scraper | Android app store reviews (free) |
| 1141 <!-- id:1141 --> | App Store Reviews Scraper | iOS App Store reviews (free) |
| 219 <!-- id:219 --> | Booking.com Hotel Listing Scraper | Global Booking.com hotel listings (free) |
| 1037 <!-- id:1037 --> | Booking.com Hotel Details Scraper (for Germany) | Germany Booking hotel details (free) |
| 120 <!-- id:120 --> | Airbnb Room Details Scraper | Global Airbnb room details (free) |
| 1282 <!-- id:1282 --> | Airbnb Scraper (by Keyword) | Airbnb search listings (free) |
| 1994 <!-- id:1994 --> | Airbnb Review Details Scraper EN | Global Airbnb reviews (free) |
| 766 <!-- id:766 --> | Zillow Listing Scraper (by URL) | US real estate listings by URL |
| 1763 <!-- id:1763 --> | Zillow Details Scraper | US property details (free) |
| 1684 <!-- id:1684 --> | Realtor Scraper | US Realtor.com property listings |
| 1196 <!-- id:1196 --> | Suumo Apartments Listings Scraper | Japan Suumo apartment listings (free) |

## Regional directories and B2B registries

| id | Template | Market | Best for |
|---|---|---|---|
| 7 <!-- id:7 --> | Yellow Pages Scraper | US | Free US business directory |
| 1059 <!-- id:1059 --> | Gelbe Seiten Scraper | Germany | Local businesses (free) |
| 908 <!-- id:908 --> | Das Telefonbuch Lead Scraper | Germany | Local businesses (free) |
| 1034 <!-- id:1034 --> | North Data Scraper | Germany | Filed company registry data (free) |
| 1375 <!-- id:1375 --> | Pagesjaunes Business Info Scraper | France | Local businesses |
| 2143 <!-- id:2143 --> | Pappers.fr Entreprise Info Scraper (avancé) | France | Filed company registry data (free) |
| 1199 <!-- id:1199 --> | Kompass Data Scraper | Global | Free global B2B supplier directory |
| 858 <!-- id:858 --> | Clutch Scraper (Company Listing) | Global | Software and agency directory |
| 772 <!-- id:772 --> | GoodFirms Scraper (Company Directory) | Global | Free B2B vendor directory |
| 560 <!-- id:560 --> | Hot Pepper Beauty Scraper | Japan | Hair salons and beauty shops (free) |
| 1640 <!-- id:1640 --> | Naver Blog SERP Scraper | Korea | Korean brand mentions and reviews (free) |
| 1381 <!-- id:1381 --> | Naver Search Scraper | Korea | Korean SERP results (free) |

## Platforms with no preset cloud template

- **Instagram and Facebook:** no active cloud templates in the Template Gallery. State the gap plainly; Cloud Agent can attempt public web pages only (login-walled content remains restricted).
- **SEO authority tools (Ahrefs, SEMrush, SimilarWeb, Moz):** no preset templates for backlinks, domain authority, or keyword search volume. Direct the user to a dedicated SEO tool.
- **Temu, TikTok Shop, Google Trends, and niche sites:** route to Octoparse Cloud Agent (`references/cloud-agent.md`) or, for pay-per-use Data Hub Apps, the separate Data Hub MCP (`https://mcp-v2.octoparse.com`).
