# Influencer vetting and trend research

Discover creators, inspect posting cadence and engagement signals, and track rising topics across TikTok, YouTube, X, Reddit, Pinterest, Xiaohongshu, Amazon, and news.

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Creator vetting or trend discovery?

| The user wants | Go to |
|---|---|
| Shortlist creators, audit engagement, read comments or video transcripts | [Creator vetting](#creator-vetting) |
| Spot rising keywords, trending categories, viral posts, or product demand | [Trend research](#trend-research) |

## Creator vetting

### Live cloud templates

| id | Template | Platform | Best for |
|---|---|---|---|
| 2106 <!-- id:2106 --> | TikTok Profile Scraper | TikTok | Creator profile stats and recent video list |
| 802 <!-- id:802 --> | TikTok Video Details & Comments Scraper | TikTok | Video metrics plus comments in one pass |
| 1996 <!-- id:1996 --> | TikTok Video Details Scraper | TikTok | Video-level views, likes, shares |
| 1813 <!-- id:1813 --> | YouTube Channel Scraper (Free) | YouTube | Free channel overview |
| 262 <!-- id:262 --> | YouTube Channel Scraper | YouTube | Deep channel stats (40 fields) |
| 10 <!-- id:10 --> | YouTube Video List Scraper | YouTube | Free recent video list and posting cadence |
| 2408 <!-- id:2408 --> | YouTube Shorts Scraper | YouTube | Shorts views and engagement |
| 1440 <!-- id:1440 --> | YouTube Transcript Scraper | YouTube | Spoken sponsorship and brand-mention checks |
| 252 <!-- id:252 --> | YouTube Details & Comments Scraper (Free) | YouTube | Free video engagement and audience comments |
| 263 <!-- id:263 --> | Twitter Scraper (by Account URL) | X | Creator post frequency and engagement |
| 208 <!-- id:208 --> | Twitter (X) Comments Scraper | X | Audience replies on key posts |
| 1779 <!-- id:1779 --> | Xiaohongshu Post Details Scraper | Xiaohongshu | Post engagement metrics (free) |
| 2075 <!-- id:2075 --> | Social Media Finder | Cross-platform | Locate a creator's links across platforms |

### Recipe: TikTok and YouTube creator vetting

**When:** The user wants to evaluate a list of creators by posting frequency, engagement ratio, audience sentiment, and past brand sponsorships.

1. **Discover creators (if they have keywords only):** run `799` (`TikTok Search Scraper (No Login Required)`) or `2411` (`YouTube Search Scraper`).
2. **Pull channel and recent posts:** run `2106` (`TikTok Profile Scraper`) for TikTok profiles, or `1813` / `262` (`YouTube Channel Scraper`) plus `10` (`YouTube Video List Scraper`) for YouTube channels.
3. **Check spoken brand deals and audience quality:** run `1440` (`YouTube Transcript Scraper`) on recent videos to spot sponsored segments, and `802` / `252` for comment quality.
4. **Compute engagement ratios after export:** calculate `(likes + comments) / views` or `(likes + comments) / followers` in chat from the exported rows.

## Trend research

### Live cloud templates

| id | Template | Platform | Best for |
|---|---|---|---|
| 2434 <!-- id:2434 --> | Pinterest Trends Scraper | Pinterest | Free trending topics and seasonal search trends |
| 2349 <!-- id:2349 --> | Pinterest Search Scraper | Pinterest | Visual and product trend discovery by keyword |
| 799 <!-- id:799 --> | TikTok Search Scraper (No Login Required) | TikTok | Viral videos by keyword or hashtag |
| 2411 <!-- id:2411 --> | YouTube Search Scraper | YouTube | Rising video topics by keyword |
| 2067 <!-- id:2067 --> | Reddit Search Scraper | Reddit | Niche community pain points and trend signals |
| 2037 <!-- id:2037 --> | Reddit Subreddit Scraper | Reddit | Active discussions in target subreddits |
| 2494 <!-- id:2494 --> | Reddit User Scraper | Reddit | Power-user and community contributor history |
| 2015 <!-- id:2015 --> | Amazon Best Sellers Scraper | Amazon | Free category product-demand rankings |
| 1370 <!-- id:1370 --> | Google News Scraper | News | Media coverage volume by topic |
| 1783 <!-- id:1783 --> | Xiaohongshu Search Result Scraper (by keyword) | Xiaohongshu | Chinese consumer trend discovery (free) |
| 2035 <!-- id:2035 --> | Hwahae Category Trending Ranking Scraper | Korea | Korean beauty category trend rankings (free) |

### Recipe: Cross-platform product and topic trend scan

**When:** The user wants to validate whether a category or product idea is gaining traction.

1. Run `2434` (`Pinterest Trends Scraper`) and `799` (`TikTok Search Scraper (No Login Required)`) for visual and social momentum.
2. Run `2067` (`Reddit Search Scraper`) or `2037` (`Reddit Subreddit Scraper`) to capture real buyer questions and complaints.
3. Run `2015` (`Amazon Best Sellers Scraper`) to check retail category demand.
4. For Google Trends or niche trend boards with no preset template, route to Octoparse Cloud Agent (`../cloud-agent.md`).

## Coverage gaps

- **Instagram and Facebook:** no active cloud templates in the Template Gallery. State the gap plainly rather than substituting another platform.
- **Google Trends:** no preset cloud template; use Cloud Agent Quick Run (`create_agent_data_task`) or Build & Run (`create_agent_scraper`) if needed.

## Do not

- Promise preset Instagram or Facebook creator scraping.
- Treat raw follower counts as reach or verified engagement. Compute engagement ratios from recent posts and state that public counters are not bot-filtered.
- Prefer `2106`, `802`, `1996`, or `799` for TikTok workflows instead of generic TikTok scrapers.

## Report

Give the user the shortlisted creators or trends, the metrics and date window collected, computed engagement ratios where applicable, and any uncovered platforms (such as Instagram).
