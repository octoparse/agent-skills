# Social listening and brand monitoring

Cloud templates cover major social platforms, forums, and news. Use this guide when the user needs to find mentions, track accounts, or monitor conversation.

When the user already knows which posts or videos to inspect and only wants comments, use `review-reputation-analysis.md`. For creator vetting and trend scans, see `influencer-and-trends.md`.

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Discovery or tracking?

| The user asks | Approach |
|---|---|
| "what are people saying about <brand>" | Search or hashtag templates across platforms |
| "watch <competitor>'s account" | Profile and post-list templates for that account |
| "what's trending in <topic>" | Trending and subreddit templates |
| "who is talking about us" | Search templates, then a comments pass |

Brand monitoring usually takes two passes: search to find posts, then a comments pass on the posts that matter.

## Twitter / X

| id | Template | Acct |
|---|---|---|
| 288 <!-- id:288 --> | Twitter Advanced Search Scraper | FREE |
| 208 <!-- id:208 --> | Twitter (X) Comments Scraper | FREE |
| 263 <!-- id:263 --> | Twitter Scraper (by Account URL) | FREE |
| 1838 <!-- id:1838 --> | Twitter Advanced Search Comments Scraper | FREE |
| 1606 <!-- id:1606 --> | Twitter Follower & Following Scraper | **STANDARD** |
| 2146 <!-- id:2146 --> | Twitter People Search Scraper | FREE |

288, 263, and 1838 run an internal second stage. Do not chain a Twitter detail template after them, and do not rule them out when the catalog marks their fields unknown.

## TikTok

| id | Template | Acct |
|---|---|---|
| 2106 <!-- id:2106 --> | TikTok Profile Scraper | FREE |
| 802 <!-- id:802 --> | TikTok Video Details & Comments Scraper | **STANDARD** |
| 1996 <!-- id:1996 --> | TikTok Video Details Scraper | FREE |
| 799 <!-- id:799 --> | TikTok Search Scraper (No Login Required) | **STANDARD** |

799 handles keyword and hashtag discovery without requiring a logged-in TikTok session; quote live per-line pricing from `get_template`.

802 returns details and comments in one pass for less per line than 1996 charges for details alone. Prefer 802 when comments matter.

## YouTube

| id | Template | Pricing / Acct |
|---|---|---|
| 262 <!-- id:262 --> | YouTube Channel Scraper | FREE |
| 1813 <!-- id:1813 --> | YouTube Channel Scraper (Free) | FREE |
| 10 <!-- id:10 --> | YouTube Video List Scraper | FREE |
| 2411 <!-- id:2411 --> | YouTube Search Scraper | $0.96/1k |
| 2408 <!-- id:2408 --> | YouTube Shorts Scraper | $2.03/1k (credits) |
| 2403 <!-- id:2403 --> | YouTube Details & Comments Scraper | $0.6/1k |
| 252 <!-- id:252 --> | YouTube Details & Comments Scraper | FREE |
| 265 <!-- id:265 --> | YouTube Comments & Replies Scraper | **STANDARD** |
| 1494 <!-- id:1494 --> | YouTube Community Scraper | FREE |
| 1440 <!-- id:1440 --> | YouTube Transcript Scraper | **STANDARD** |

262 returns 40 fields; 1813 is free with fewer fields. Start with 1813 or 10 unless the extra fields matter.

1440 Transcript is the only template that returns spoken audio transcripts, which helps when brand mentions occur in speech rather than descriptions.

## Reddit

| id | Template | Pricing / Acct |
|---|---|---|
| 2067 <!-- id:2067 --> | Reddit Search Scraper | $0.2/1k |
| 2037 <!-- id:2037 --> | Reddit Subreddit Scraper | FREE |
| 1957 <!-- id:1957 --> | Reddit Post & Comments Scraper | **STANDARD** |
| 2494 <!-- id:2494 --> | Reddit User Scraper | $0.1/1k |

Reddit templates cost far less per line than other social platforms here. Run 2067 to find threads, then 1957 for full comment trees.

## Korea

Korea's social coverage is its second strongest area after e-commerce.

| id | Template | Acct |
|---|---|---|
| 1552 <!-- id:1552 --> | Dcinside Scraper | FREE |
| 1640 <!-- id:1640 --> | Naver Blog SERP Scraper | **STANDARD** |
| 2144 <!-- id:2144 --> | Naver Blog Content Scraper | FREE |
| 1667 <!-- id:1667 --> | Naver News Scraper | FREE |

Naver Blog carries much of Korea's brand and product conversation, and Dcinside is a major forum. Run 1640 to find blog URLs and 2144 to extract full post text. For Korean listening, prefer these templates over global ones.

## Other platforms and news

| id | Template | Market | Acct |
|---|---|---|---|
| 2434 <!-- id:2434 --> | Pinterest Trends Scraper | global | FREE |
| 1779 <!-- id:1779 --> | Xiaohongshu Post Details Scraper | China | FREE |
| 1783 <!-- id:1783 --> | Xiaohongshu Search Result Scraper (by keyword) | China | FREE |
| 1353 <!-- id:1353 --> | Xiaohongshu Hashtag Page Scraper | China | FREE |
| 1464 <!-- id:1464 --> | Gab Scraper | global | FREE |
| 2075 <!-- id:2075 --> | Social Media Finder | global | FREE |
| 1370 <!-- id:1370 --> | Google News Scraper | global | $0.3/1k |
| 557 <!-- id:557 --> | Yahoo News Scraper | Japan | **STANDARD** |
| 1116 <!-- id:1116 --> | Yahoo News Comments Scraper | Japan | **STANDARD** |
| 884 <!-- id:884 --> | News Picks Article Scraper | Japan | **STANDARD** |

**Instagram and Facebook have no preset cloud templates.** When a request names either, state that plainly instead of substituting another platform silently. Run the covered platforms (X, Reddit, TikTok, and YouTube). Octoparse Cloud Agent (`../cloud-agent.md`) can target public web pages where no template exists, though login-walled social platforms remain restricted.

## Do not

- Promise preset template coverage for Instagram or Facebook. Neither exists in the Template Gallery.
- Promise sentiment scores. Templates return post and comment text; scoring happens after export.
- Chain a detail template after 288, 263, or 1838. All three already run an internal second stage.
- Treat follower counts or engagement metrics as unique reach. Platforms do not deduplicate or filter bots in public counters.
- Run 799 or 2408 without flagging their per-line pricing from `get_template`.
- Treat hashtag or search results as complete history. Platforms cap pagination depth, so runs return a recent slice.

## Report

Give the user which platforms were covered and which were not (naming Instagram and Facebook explicitly when relevant), the volume collected against pagination limits, the capture window, and note that sentiment analysis is a post-export step.
