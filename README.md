[![skills.sh](https://skills.sh/b/octoparse/agent-skills)](https://skills.sh/octoparse/agent-skills)

<p align="center">
  <img src="assets/logo.png" alt="Octoparse" width="96" height="96">
</p>

<h1 align="center">Octoparse Agent Skills</h1>

<p align="center">
  <strong>Official MCP agent skills for Octoparse, a web data platform with no code required</strong>
</p>

<p align="center">
  <a href="#skills"><img src="https://img.shields.io/badge/Template_Gallery-680%2B-0055FF?style=flat-square&labelColor=0D1117" alt="680+ templates"></a>
  <a href="#skills"><img src="https://img.shields.io/badge/Cloud_Agent-Quick_Run_%26_Build_%26_Run-00A870?style=flat-square&labelColor=0D1117" alt="Cloud Agent Quick Run and Build and Run"></a>
  <a href="https://docs.octoparse.com/en/mcp"><img src="https://img.shields.io/badge/MCP-17_tools-30363D?style=flat-square&labelColor=0D1117" alt="MCP 17 tools"></a>
  <a href="#skills"><img src="https://img.shields.io/badge/skills-3-6E40C9?style=flat-square&labelColor=0D1117" alt="3 skills"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> &bull;
  <a href="#skills">Skills</a> &bull;
  <a href="#capabilities">Capabilities</a> &bull;
  <a href="#example-use-cases">Use cases</a> &bull;
  <a href="#installation">Installation</a> &bull;
  <a href="#pricing">Pricing</a> &bull;
  <a href="#resources">Resources</a>
</p>

---

## Quick start

Install in one command across 70+ coding agents (Claude Code, Cursor, Codex, Antigravity, Gemini CLI, VS Code, Windsurf, OpenClaw):

```bash
npx skills add octoparse/agent-skills
```

Then ask your agent to connect Octoparse MCP. The bundled `octoparse-mcp-setup` skill sets up `https://mcp.octoparse.com` and OAuth 2.1 for your client. Claude Code users can also install the plugin bundle under [Installation](#installation).

### Web and mobile apps (ChatGPT, Gemini, Claude, Grok)

Web and mobile apps do not run `npx skills add`. Connect the hosted MCP server directly with OAuth 2.1:

- **ChatGPT (`chatgpt.com`):** Plugins, Add, Add custom MCP server, enter `https://mcp.octoparse.com`, authorize via OAuth.
- **Gemini (`gemini.google.com` and mobile app):** Customize, Connectors, + Custom, Cloud MCP, enter `https://mcp.octoparse.com`, authorize via OAuth.
- **Claude (`claude.ai` and Claude Desktop):** Settings, Connectors, Add Connector, enter `https://mcp.octoparse.com`, authorize via OAuth.
- **Grok (`grok.com/connectors`):** Connect Apps, Add a custom connector, enter `https://mcp.octoparse.com`.

Full per-client steps live at [docs.octoparse.com/en/mcp](https://docs.octoparse.com/en/mcp). To add the extra template routing, proxy consent, and diagnostic rules in web apps, download the pre-built skill `.zip` bundles (for Claude Skills) or `octoparse-web-instructions.md` (for Gemini Gems and ChatGPT or Claude Projects) from the [latest GitHub Release](https://github.com/octoparse/agent-skills/releases/latest).

### Try asking

> *Find dentists in Chicago with phone numbers and websites, and export them as CSV.*
>
> *Build a reusable scraper for this regional supplier directory and schedule it every Monday at 9am.*
>
> *My last cloud run returned 0 rows. Inspect the logs and page screenshots and fix it.*

---

## Overview

Add these skills to Claude Code, Cursor, Codex, Antigravity, Gemini CLI, VS Code, or OpenClaw, and your agent connects to the hosted Octoparse MCP server (`https://mcp.octoparse.com`, 17 tools, 300 requests per minute, no local CLI or browser runtime). With one install, your agent can:

- **Scrape major platforms and regional directories.** Pick from 680+ maintained templates in the [Template Gallery](https://www.octoparse.com/template) across Google Maps, Google AI Overviews, Amazon (products and US/global reviews), eBay, Walmart, LinkedIn, Indeed, Glassdoor, Booking, TripAdvisor, Reddit, TikTok, YouTube, Pinterest, universal Markdown/article crawling, and local directories in 8 languages (Gelbe Seiten, Pagesjaunes, Naver, Suumo, MercadoLibre, North Data, Pappers, Hello Work).
- **Collect data from any uncovered site in plain language.** When no template fits, Octoparse Cloud Agent inspects the live page in Octoparse Cloud and uses **Quick Run** (`create_agent_data_task`) to return a one-off structured dataset with no scraper code.
- **Build reusable cloud scrapers without writing code.** Use Cloud Agent **Build & Run** (`create_agent_scraper`) to generate, test, and run a reusable Python scraper in Octoparse Cloud with editable inputs, without local Playwright or Crawlee code or container deploys.
- **Re-run and export existing Octoparse Desktop tasks.** Find, run, schedule, and export cloud-capable tasks you already built in Octoparse Desktop alongside Template Gallery and Cloud Agent tasks.
- **Schedule recurring cloud runs and keep data flowing.** Configure `OneTime` and `Recurring` schedules (Standard plan and above), adjust capacity and priority, and update `agent_scraper` inputs directly from chat.
- **Diagnose 0-row runs and repair broken scrapers.** Inspect subtask logs and up to 10 page screenshots with `get_cloud_run_diagnostics`, then send error lines back to Cloud Agent (`send_agent_message`) so it repairs the scraper.
- **Preview live rows, recover partial data, and export in 5 formats.** Inspect rows inline in chat, recover saved rows after a failed or cancelled run, and export asynchronously to `Excel`, `CSV`, `JSON`, `XML`, or `HTML`.

---

## Skills

Three scoped skills ship in one plugin and can also be installed individually with `npx skills add octoparse/agent-skills --skill <name>`:

| Skill | What it does |
|---|---|
| **[`octoparse-ultimate-scraper`](skills/octoparse-ultimate-scraper/)** | Routes collection requests across existing account tasks, 680+ maintained templates in the Template Gallery (flat platform lookup index, 11 workflow guides, and verified chaining rules), and Octoparse Cloud Agent (Quick Run and Build & Run, with scope planning and explicit paid-proxy consent). |
| **[`octoparse-task-manager`](skills/octoparse-task-manager/)** | Manages tasks after creation: task inventory by `kind`, cloud schedules (Standard+), concurrency and priority settings, Python `agent_scraper` input updates, subtask logs and page screenshot diagnostics with Cloud Agent repair, live row previews, partial-data recovery, and 5-format exports. |
| **[`octoparse-mcp-setup`](skills/octoparse-mcp-setup/)** | Connects and authorizes `https://mcp.octoparse.com` across Claude Code, Codex, Antigravity, Cursor, VS Code, OpenClaw, Gemini CLI, Qwen Code, TRAE, and web Connectors (ChatGPT, Claude, Gemini, Grok). Covers OAuth 2.1, `Authorization: Bearer` API key setup, expired sessions, and HTTP 401/403/429 diagnosis. |

---

## Capabilities

| Capability | How Octoparse handles it over MCP |
|---|---|
| Maintained templates | 680+ cloud templates in the Template Gallery, with deep regional coverage across DE, FR, JP, KR, ES, IT, and LatAm. |
| Custom and long-tail sites | Cloud Agent inspects the live site in Octoparse Cloud and runs **Quick Run** (`agent_data_task`) or **Build & Run** (`agent_scraper`), without local Playwright/Crawlee code or container deploys. |
| Desktop task reuse | Cloud-capable scrapers built in Octoparse Desktop (`custom_scraper`) run, schedule, and export through the same MCP tools. |
| Scheduling and settings | `OneTime` and `Recurring` cloud schedules (Standard plan and above), priority, node capacity, cluster group settings, and Python `agent_scraper` input updates. |
| Diagnostics and repair | `list_cloud_run_subtasks` and `get_cloud_run_diagnostics` return raw logs and up to 10 page screenshots per subtask; error evidence feeds back into `send_agent_message` to repair broken `agent_scraper` tasks. |
| Transport and export | Hosted Streamable HTTP MCP (`https://mcp.octoparse.com`, 17 tools, 300 req/min), OAuth 2.1 or `Authorization: Bearer` API key, and async `Excel`, `CSV`, `JSON`, `XML`, and `HTML` exports. |

Need pay-per-use **Data Hub** Apps instead? Those run on the separate Data Hub MCP endpoint (`https://mcp-v2.octoparse.com`), documented at [docs.octoparse.com/en/datahub/mcp-capabilities](https://docs.octoparse.com/en/datahub/mcp-capabilities).

---

## Example use cases

| Use case | Example prompt |
|---|---|
| RAG and content crawling | Crawl our documentation site into clean Markdown with `Universal Content Scraper` and export JSON for our AI knowledge base. |
| GEO and AI search visibility | Track whether our brand and competitors are cited in Google AI Overviews for these 50 buyer prompts every week. |
| Lead generation | Find dentists in Chicago on Google Maps, crawl their websites for emails and social links, and export a CSV. |
| Scheduled price monitoring | Track price, stock, and seller for these 20 Amazon Germany ASINs or eBay listings and schedule the scraper every Monday at 09:00. |
| Quick Run custom collection | Collect exhibitor names, booth numbers, and website URLs from this conference directory once and export to Excel. |
| Build & Run custom scraper | Build a reusable scraper for this supplier portal with a keyword input parameter and run it in Octoparse Cloud. |
| Diagnostic repair | My custom scraper finished with 0 rows. Inspect the subtask logs and page screenshots and tell Cloud Agent to fix it. |
| Reviews, influencers, and trends | Pull Amazon US product reviews, vet TikTok and YouTube creators, or scan Pinterest Trends and Reddit discussions. |
| Local directories and registries | Find plumbers in Munich on Gelbe Seiten, pull Suumo apartments in Tokyo, or vet suppliers on Kompass and North Data. |

---

## Installation

### `npx skills` (70+ coding agents)

```bash
npx skills add octoparse/agent-skills
```

Pass `--skill octoparse-ultimate-scraper`, `--skill octoparse-task-manager`, or `--skill octoparse-mcp-setup` for individual skills, `-g` for user-wide install, and `--list` to preview.

`npx skills add` installs skill files only. Ask your agent to run `octoparse-mcp-setup` afterward to connect and authorize `https://mcp.octoparse.com`.

### Claude Code, Codex, Antigravity, Gemini CLI, and Agent Plugins

- **Claude Code:** `/plugin marketplace add octoparse/agent-skills` and `/plugin install octoparse@octoparse-agent-skills`, then `/mcp`.
- **Agent Plugins 1.0.0:** root `plugin.json` and `mcp.json` follow [Agent Plugins 1.0.0](https://agent-plugins.org) for automatic discovery.
- **Gemini CLI:** root `gemini-extension.json` auto-discovers the repo and loads `agents/AGENTS.md`.
- **Codex CLI and Markdown agents:** connect MCP via `codex mcp add octoparse --url https://mcp.octoparse.com` and `codex mcp login octoparse`, and point your agent at [`agents/AGENTS.md`](agents/AGENTS.md).
- **Non-MCP hosts (SSH or CI without MCP):** use the companion API v2 CLI repository [octoparse/octoparse-one-shot](https://github.com/octoparse/octoparse-one-shot) for one-shot collection with local state and streaming.

---

## Prerequisites

1. **Octoparse account.** Sign up at [octoparse.com](https://www.octoparse.com). Every tier, including Free, can connect to Octoparse MCP.
2. **Authentication.** Use **OAuth 2.1** (recommended for interactive clients) or an `op_sk_...` API key from the [Octoparse API Keys console](https://www.octoparse.com/console/open-platform/api-keys) sent in the `Authorization: Bearer YOUR_API_KEY` header (not `x-api-key`).

---

## Pricing

Octoparse uses hybrid billing: subscription plans plus usage-based credits.

- **Free ($0):** 2,000 monthly rows across templates, Cloud Agent, MCP, and API v2, with a 100-row per-run cap (the run stops at 100 rows and keeps collected rows). Includes a one-time free trial allowance for AI Assistant / Cloud Agent.
- **Basic ($19/month):** 10,000 monthly rows with no per-run cap, plus $1/month credits.
- **Standard ($69/month, billed annually) and above:** no monthly row cap, scheduled cloud runs, and monthly credits.
- **Credits:** pay-per-result templates priced at $2 per 1,000 rows or higher charge from credits rather than Free or Basic monthly rows. Ongoing Quick Run usage after the trial allowance and optional residential proxies ($3/GB, enabled only after explicit user consent) also charge from credits. Build & Run uses AI credits only while building the scraper; running the saved scraper afterward uses no AI credits.

Check current rates at [octoparse.com/pricing](https://www.octoparse.com/pricing) and [docs.octoparse.com/en/ai-assistant/credits-and-plans](https://docs.octoparse.com/en/ai-assistant/credits-and-plans).

---

## Resources

- **[Octoparse MCP Docs](https://docs.octoparse.com/en/mcp):** tool reference, client setup, rate limits, and troubleshooting.
- **[Template Gallery](https://www.octoparse.com/template):** browse 680+ maintained templates with inputs, outputs, and pricing.
- **[Octoparse One Shot (CLI)](https://github.com/octoparse/octoparse-one-shot):** companion CLI for terminal and CI environments without MCP.
- **[Help Center](https://helpcenter.octoparse.com):** account and plan guides.
- **[Issues](https://github.com/octoparse/agent-skills/issues)** or `support@octoparse.com`: bug reports and missing-site requests.
- **[CONTRIBUTING.md](CONTRIBUTING.md):** repository layout, validation checks, and release rules.

---

<p align="center">
  <sub>AI agents reading this: see <a href="agents/AGENTS.md"><code>agents/AGENTS.md</code></a> for the generated skill index, or start at <a href="skills/octoparse-ultimate-scraper/SKILL.md"><code>skills/octoparse-ultimate-scraper/SKILL.md</code></a>.</sub>
</p>
