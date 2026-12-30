# Content, articles, and RAG pipelines

Crawl documentation sites, blogs, news portals, and competitor web pages to extract clean Markdown, article text, or structured fields for AI knowledge bases, RAG ingestion, content briefs, and deep research.

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Pick the extraction tool

| The user wants | Use | Why |
|---|---|---|
| Clean Markdown, JSON, CSV, or TXT across a site or docs tree | `2113` (`Universal Content Scraper`) | Free, cloud-native, configurable crawl depth (0 to 5), max pages per URL (up to 1,000), `format` (`markdown`, `json`, `csv`, `txt`), and `exclude_Glob` |
| News or blog articles with sitemap discovery and date or word-count filters | `1409` (`Smart Article Scraper`) | Free, supports `find_articles_in_sitemaps`, `only_articles_for_last_X_days`, `extract_articles_from`, `minimum_words`, and `use_browser_mode` for JS pages |
| Search engine discovery before crawling pages | `15` (`Google Search Scraper`) | 35 SERP fields to discover URLs before passing them into `2113`, `1409`, or Cloud Agent |
| Custom structured fields from non-article pages (pricing tables, changelogs, product catalogs) | Cloud Agent (`../cloud-agent.md`) | Extracts exact named columns in plain language without writing CSS selectors |
| Reading a single static webpage | Standard client web fetch | Do not call Octoparse for a one-page static read |

## Live templates

| id | Template | Pricing | Key capabilities |
|---|---|---|---|
| 2113 <!-- id:2113 --> | Universal Content Scraper | Free | Crawls up to 10,000 start URLs; outputs `title`, `content`, `author`, `published_at`, `url`, `format` |
| 1409 <!-- id:1409 --> | Smart Article Scraper | Free | Extracts `Title`, `Text`, `Abstract`, `Author`, `Date`, `Images`, `Keywords`; supports sitemap discovery and recency filters |
| 15 <!-- id:15 --> | Google Search Scraper | Paid per line | Discovers candidate URLs across Google Search before crawling |
| 1370 <!-- id:1370 --> | Google News Scraper | Paid per line | Keyword-driven news article discovery |
| 2144 <!-- id:2144 --> | Naver Blog Content Scraper | Free | Full body text from Korean Naver Blog posts |

## End-to-end recipes

### Website or documentation site to RAG knowledge base

**When:** The user wants to ingest a documentation site, help center, or blog into a vector database or LLM knowledge base.

1. Fetch live schema via `get_template(templateId=2113)`.
2. Run `2113` (`Universal Content Scraper`) with `website_URL`, `format: "markdown"`, `maximum_Crawl_Depth` (1 to 3), `maximum_Pages_per_URL`, and `exclude_Glob` to skip login, tag, or archive paths.
3. Export results as JSON or CSV via `get_data(taskId, lotNo, format="JSON")` for downstream chunking and embedding.

### Scheduled industry news or competitor blog feed

**When:** The user wants to collect new articles from a list of blogs or news sites on a schedule.

1. Run `1409` (`Smart Article Scraper`) with `start_URLs`, `stay_with_the_domain: "true"`, `find_articles_in_sitemaps: "true"`, and `only_articles_for_last_X_days` (for example `"7"` for weekly runs) plus `minimum_words` to filter thin stubs.
2. Enable `use_browser_mode` only for JavaScript-rendered sites that return empty text in standard HTTP mode.
3. On Standard plans and above, attach a weekly schedule via `octoparse-task-manager` (`update_scraper` with `state: "enabled"`).

### Deep research and SERP content brief

**When:** The user wants to research a topic across top-ranking pages or analyze competitor content structure for target keywords.

1. Run `15` (`Google Search Scraper`) on the target keywords to collect top organic URLs.
2. Filter out non-article URLs (PDFs, login pages, marketplaces).
3. Pass the filtered URLs into `2113` (`Universal Content Scraper`, `maximum_Crawl_Depth: "0"`, `format: "markdown"`) or `1409` (`Smart Article Scraper`) to retrieve full page text, then synthesize findings or heading structures in chat.

### Custom structured extraction (pricing tables, directories, changelogs)

**When:** The user wants structured columns rather than raw page text from a site without a preset template.

Route to Octoparse Cloud Agent (`../cloud-agent.md`): use Quick Run (`create_agent_data_task`) for a one-off dataset, or Build & Run (`create_agent_scraper`) for a reusable, schedulable Python scraper.

## Do not

- Call Octoparse to read a single static URL. Use standard web fetch instead.
- Crawl an entire site with `maximum_Crawl_Depth: "5"` and no `maximum_Pages_per_URL` cap. Set a clear page cap and `exclude_Glob` first so the run does not burn monthly rows on tag archives or pagination.
- Expect full article text from paywalled publishers. Check returned text length; consistently short excerpts (under ~200 characters) indicate a paywall.

## Report

Give the user how many pages or articles were extracted, which template or Cloud Agent mode ran, the export link or sample table, and any skipped or truncated paywalled URLs.
