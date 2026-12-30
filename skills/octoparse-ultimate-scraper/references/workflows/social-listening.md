# Social listening and brand monitoring

45 cloud templates cover social platforms and news. Use this guide when the user needs to find mentions, track accounts, or monitor conversation.

When the user already knows which posts or videos to inspect and only wants comments, use `review-reputation-analysis.md`.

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
| 209 <!-- id:209 --> | Twitter Scraper (by hashtag) | FREE |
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
| 1578 <!-- id:1578 --> | TikTok Search Scraper (Login Required) | FREE |

1578 is free but requires a logged-in session; 799 is billed and requires no login. Ask which trade-off the user prefers before selecting.

802 returns details and comments for less per line than 1996 charges for details alone. Prefer 802.

## YouTube

| id | Template | Acct |
|---|---|---|
| 262 <!-- id:262 --> | YouTube Channel Scraper | FREE |
| 1813 <!-- id:1813 --> | YouTube Channel Scraper (Free) | FREE |
| 10 <!-- id:10 --> | YouTube Video List Scraper | FREE |
| 1745 <!-- id:1745 --> | YouTube Video List Scraper (by URL) | FREE |
| 252 <!-- id:252 --> | YouTube Details & Comments Scraper | FREE |
| 265 <!-- id:265 --> | YouTube Comments & Replies Scraper | **STANDARD** |
| 1494 <!-- id:1494 --> | YouTube Community Scraper | FREE |
| 1440 <!-- id:1440 --> | YouTube Transcript Scraper | **STANDARD** |

262 returns 40 fields and is billed; 1813 is free with fewer fields. Start free unless the extra fields matter.

1440 Transcript is the only template that returns spoken audio transcripts, which helps when brand mentions occur in speech rather than descriptions.

## Reddit

| id | Template | Acct |
|---|---|---|
| 2067 <!-- id:2067 --> | Reddit Search Scraper | FREE |
| 2037 <!-- id:2037 --> | Reddit Subreddit Scraper | FREE |
| 1957 <!-- id:1957 --> | Reddit Post & Comments Scraper | **STANDARD** |
| 1044 <!-- id:1044 --> | Reddit Trending Scraper | FREE |

Reddit templates cost far less per line than other social platforms here. Run 2067 to find threads, then 1957 for full comment trees.

## Korea

Korea's social coverage is its second strongest area after e-commerce.

| id | Template | Acct |
|---|---|---|
| 1552 <!-- id:1552 --> | Dcinside Scraper | FREE |
| 1640 <!-- id:1640 --> | Naver Blog SERP Scraper | **STANDARD** |
| 1667 <!-- id:1667 --> | Naver News Scraper | FREE |

Naver Blog carries much of Korea's brand and product conversation, and Dcinside is a major forum. For Korean listening, prefer these three over global templates.

## Other platforms and news

| id | Template | Market | Acct |
|---|---|---|---|
| 1783 <!-- id:1783 --> | Xiaohongshu Search Result Scraper (by keyword) | China | FREE |
| 1353 <!-- id:1353 --> | Xiaohongshu Hashtag Page Scraper | China | FREE |
| 1464 <!-- id:1464 --> | Gab Scraper | global | FREE |
| 2075 <!-- id:2075 --> | Social Media Finder | global | FREE |
| 500 <!-- id:500 --> | Email & Social Media Finder | Germany | FREE |
| 1370 <!-- id:1370 --> | Google News Scraper | global | FREE |
| 1747 <!-- id:1747 --> | Google News Scraper (by URL) | global | FREE |
| 557 <!-- id:557 --> | Yahoo News Scraper | Japan | **STANDARD** |
| 1116 <!-- id:1116 --> | Yahoo News Comments Scraper | Japan | **STANDARD** |
| 884 <!-- id:884 --> | News Picks Article Scraper | Japan | **STANDARD** |

**Instagram and Facebook have no preset cloud templates.** When a request names either, state that plainly instead of substituting another platform silently. Run the covered platforms (X, Reddit, TikTok, and YouTube). Octoparse Cloud Agent (`../cloud-agent.md`) can target public web pages where no template exists, though login-walled social platforms remain restricted.

## Do not

- Promise preset template coverage for Instagram or Facebook. Neither exists in the Template Gallery.
- Promise sentiment scores. Templates return post and comment text; scoring happens after export.
- Chain a detail template after 288, 263, or 1838. All three already run an internal second stage.
- Treat follower counts or engagement metrics as unique reach. Platforms do not deduplicate or filter bots in public counters.
- Use 1578 without confirming the user can provide a logged-in TikTok session, or 799 without flagging its per-line cost.
- Treat hashtag or search results as complete history. Platforms cap pagination depth, so runs return a recent slice.

## Report

Give the user which platforms were covered and which were not (naming Instagram and Facebook explicitly when relevant), the volume collected against pagination limits, the capture window, and note that sentiment analysis is a post-export step.
