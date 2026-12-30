# Jobs and talent market

Cloud templates collect job postings across global boards (LinkedIn, Indeed, Glassdoor) and deep regional markets (Japan, Germany, France, Spain, Australia). Users run them either to identify hiring employers or to analyze hiring volume and compensation.

Japan is the deepest regional market. Global LinkedIn, Indeed, and Glassdoor templates cover the US and international markets.

`<!-- id:N -->` markers are checked by `scripts/build_catalog.py validate`.

## Step 1. Identify the question

| The user asks | Read as |
|---|---|
| "find candidates for X" | Sourcing (see limitation below) |
| "who is hiring for X" | Hiring-volume market signal |
| "what do X roles pay" | Compensation research |
| "what does <company> post" | Competitor hiring tracking |

**These templates collect job postings, not candidate profiles.** No template returns resumes or candidate contact details. Sourcing here identifies employers and open roles, not individual candidates. State this clearly before running.

## Global

| id | Template | Pricing / Acct | Note |
|---|---|---|---|
| 1107 <!-- id:1107 --> | 🔥 Indeed Job Scraper | $2/1k (credits) | Broadest global Indeed coverage; built-in detail stage |
| 2307 <!-- id:2307 --> | Glassdoor Job Scraper | $0.3/1k | Global Glassdoor job postings |
| 1542 <!-- id:1542 --> | 🔥 LinkedIn Job Scraper | FREE | No login required; look up by id |
| 1746 <!-- id:1746 --> | LinkedIn Job Scraper (Login Required) | FREE | Cloud session variant; look up by id |
| 1626 <!-- id:1626 --> | LinkedIn Job Details Page Scraper | **STANDARD** | Detail pass; look up by id |

1542, 1746, and 1626 have placeholder slugs (`ffffff`, `dddddddd`, `eeeeeee`); look them up with `get_template(templateId=...)`. LinkedIn templates are fragile; expect partial results and do not rely on them for time-critical schedules.

1107 (`🔥 Indeed Job Scraper`) collects detail pages internally and costs $2 per 1,000 rows (charged from account credits). Do not chain a separate Indeed detail template after it.

## Japan

| id | Template | Pricing / Acct | Fields |
|---|---|---|---|
| 1291 <!-- id:1291 --> | Hello Work Job Listings Scraper (Cloud Only) | **STANDARD** | 59 |
| 531 <!-- id:531 --> | JP Indeed Job Listing Scraper by keywords | $0.3/1k | n/a |
| 1323 <!-- id:1323 --> | Hello Work Job Details Scraper | FREE | 18 |
| 2220 <!-- id:2220 --> | En Japan Job Listings Scraper | **STANDARD** | 16 |
| 1749 <!-- id:1749 --> | Stanby Jobs Scraper | **STANDARD** | 15 |
| 223 <!-- id:223 --> | Doda Job Listing Scraper | FREE | 9 |
| 1685 <!-- id:1685 --> | BAITORU Job Scraper | FREE | 10 |
| 932 <!-- id:932 --> | Haken Rikunabi Job Scraper | **STANDARD** | 9 |
| 1974 <!-- id:1974 --> | Yahoo! Jobcatalog List Scraper | FREE | 9 |
| 1776 <!-- id:1776 --> | KyujinBox Jobs Infomation | FREE | 9 |
| 794 <!-- id:794 --> | ReKatsu Job Listing Scraper | **STANDARD** | 8 |
| 916 <!-- id:916 --> | Kamome Job Listings Scraper | **STANDARD** | 8 |
| 785 <!-- id:785 --> | Woman Type Job Details Scraper | FREE | 9 |
| 926 <!-- id:926 --> | Openwork Job Reviews Scraper (Cloud only) | **STANDARD** | 12 |

1291 (`Hello Work`) is the richest job template at 59 fields because it pulls from Japan's public employment service. Start there for Japanese labor-market research.

1749 and 1776 have numeric slugs (`1749`, `1776`); look them up with `get_template(templateId=...)`.

926 collects employer reviews rather than postings (also listed in `review-reputation-analysis.md`).

## Germany

| id | Template | Acct |
|---|---|---|
| 921 <!-- id:921 --> | Stepstone Details Job Scraper | **STANDARD** |
| 881 <!-- id:881 --> | Stepstone Listing Job Scraper | **STANDARD** |
| 1951 <!-- id:1951 --> | Stepstone Listing Scraper by url | FREE |
| 1056 <!-- id:1056 --> | Joblift.de Job Scraper | FREE |
| 1050 <!-- id:1050 --> | Glassdoor Job Scraper (for Germany) | FREE |
| 1209 <!-- id:1209 --> | Jobs.ch Job Scraper | FREE |
| 1051 <!-- id:1051 --> | Freelancermap Job Scraper (Listing) | FREE |
| 1052 <!-- id:1052 --> | Freelancermap Job Scraper (Details) | FREE |

Stepstone splits listing from detail, and detail costs roughly twenty times more per line. Run listing first, filter, then run detail only on shortlisted roles.

For Glassdoor postings outside Germany, use global `2307` (`Glassdoor Job Scraper`).

## France

| id | Template | Acct |
|---|---|---|
| 1028 <!-- id:1028 --> | wttj Offres d'emploi Scraper | FREE |
| 1666 <!-- id:1666 --> | Hellowork Data Scraper | FREE |
| 1632 <!-- id:1632 --> | Francetravail Détails Scraper | FREE |
| 1612 <!-- id:1612 --> | Emploi-territorial Data Scraper | FREE |
| 2211 <!-- id:2211 --> | Leboncoin Emploi Infos Scraper | FREE |
| 1290 <!-- id:1290 --> | Malt freelance Info Scraper | FREE |

1632 (`Francetravail`) is France's public employment service and the strongest free source for French hiring data. 1290 (`Malt`) is the only freelance marketplace template outside Germany's Freelancermap.

## Spain and Australia

| id | Template | Market | Acct |
|---|---|---|---|
| 1206 <!-- id:1206 --> | InfoJobs Listing Scraper | Spain | FREE |
| 1207 <!-- id:1207 --> | InfoJobs Details Scraper | Spain | FREE |
| 1663 <!-- id:1663 --> | SeasonalJobs Scraper | Spain | **STANDARD** |
| 1949 <!-- id:1949 --> | Seek Listing Scraper (by URL) | Australia | FREE |
| 2142 <!-- id:2142 --> | Seek Details Scraper (by URL) | Australia | FREE |

Italy and Korea have no preset job templates. Offer Octoparse Cloud Agent (`../cloud-agent.md`) if the user names a specific public local job board.

## Do not

- Promise candidate resumes or contact details. No template returns them.
- Run a detail template across a full listing result. Stepstone detail costs roughly twenty times listing per line; filter first.
- Build a time-critical schedule on LinkedIn templates.
- Offer preset job templates for Italy or Korea. State the template gap honestly and offer Cloud Agent if the user names a public job board.
- Equate posting counts with headcount. Employers repost, cross-post, or leave filled roles online.

## Report

Give the user which job boards were covered, the posting count, and the difference between open postings and actual hiring. When they asked for candidates, restate clearly that the rows represent employers and job postings, not candidate profiles.
