[![skills.sh](https://skills.sh/b/octoparse/agent-skills)](https://skills.sh/octoparse/agent-skills)

<p align="center">
  <img src="assets/logo.png" alt="Octoparse" width="96" height="96">
</p>

<h1 align="center">Octoparse Agent Skills</h1>

<p align="center">
  <strong>Zero-code cloud web scraping, AI custom scrapers, scheduling, and visual self-healing diagnostics for coding agents</strong>
</p>

<p align="center">
  <a href="#skills"><img src="https://img.shields.io/badge/templates-670%2B-0055FF?style=flat-square&labelColor=0D1117" alt="670+ templates"></a>
  <a href="#skills"><img src="https://img.shields.io/badge/cloud_agent-any_site-00A870?style=flat-square&labelColor=0D1117" alt="Cloud Agent for any site"></a>
  <a href="https://mcp.octoparse.com"><img src="https://img.shields.io/badge/MCP-17_tools-30363D?style=flat-square&labelColor=0D1117" alt="MCP 17 tools"></a>
  <a href="#skills"><img src="https://img.shields.io/badge/skills-3-6E40C9?style=flat-square&labelColor=0D1117" alt="3 skills"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> &bull;
  <a href="#skills">Skills</a> &bull;
  <a href="#why-octoparse">Why Octoparse</a> &bull;
  <a href="#example-use-cases">Use cases</a> &bull;
  <a href="#installation">Installation</a> &bull;
  <a href="#pricing">Pricing</a> &bull;
  <a href="#resources">Resources</a>
</p>

---

## Overview

An agent is only as useful as the live web data it can reach — and the reliability with
which it can keep collecting that data over time. These skills give your agent the full
Octoparse cloud platform over a single hosted MCP connection (**no local CLI, browser
runtime, Python/Node environment, or scraper SDK to install**):

- **670+ maintained templates across 8 languages** — instant cloud scrapers for Google
  Maps, Amazon, LinkedIn, Indeed, Booking, TripAdvisor, Reddit, TikTok, and YouTube, plus
  deep local directories (Gelbe Seiten, Pagesjaunes, Naver, Suumo, MercadoLibre, North
  Data, Pappers, Hello Work).
- **Zero-code Octoparse Cloud Agent for any site** — when no template fits, describe the
  site and fields in plain language. Collect structured data once (`agent_data_task`) or
  have Cloud Agent build, verify, and run a reusable Python scraper (`agent_scraper`) in
  Octoparse's cloud — no hand-written CSS selectors, local Playwright/Crawlee code, or
  container deploys.
- **Native cloud scheduling & task management** — set `OneTime` or `Recurring` schedules
  (daily, weekly, monthly, hourly, minute-interval), tune concurrency/priority, update
  Python scraper inputs, and manage all your tasks (template, desktop-built, and agent)
  side by side.
- **Visual diagnostics & self-healing** — inspect subtask logs and **page screenshots**
  when a run returns 0 rows or stops, then feed the exact error evidence back to Cloud
  Agent to repair the scraper automatically.
- **5-format cloud export & partial recovery** — preview live rows safely in chat, recover
  available rows even after a failed or cancelled run, and export asynchronously to
  `Excel`, `CSV`, `JSON`, `XML`, or `HTML`.

---

## Quick start

```bash
npx skills add octoparse/agent-skills
```

Or, in Claude Code (installs all 3 skills and registers the hosted MCP server automatically):

```
/plugin marketplace add octoparse/agent-skills
/plugin install octoparse@octoparse-agent-skills
```

Authorize with `/mcp`, then ask for what you want:

> *Find dentists in Chicago with phone numbers and websites, and export them as CSV.*
>
> *Build a reusable scraper for this regional supplier directory and schedule it every Monday at 9am.*
>
> *My last cloud run returned 0 rows — inspect the logs and page screenshots and fix it.*

---

## Skills

Three cleanly scoped skills ship together in one plugin — no overlapping triggers — and
can also be installed individually via `npx skills add octoparse/agent-skills --skill <name>`:

| Skill | What it does |
|---|---|
| **[`octoparse-ultimate-scraper`](skills/octoparse-ultimate-scraper/)** | Unified data-collection router. Routes across your existing tasks, 670+ maintained cloud templates (9 domain workflow guides + verified chaining rules), and Octoparse Cloud Agent (one-shot data tasks & reusable custom scrapers, with plan-first scope alignment and explicit paid-proxy consent). |
| **[`octoparse-task-manager`](skills/octoparse-task-manager/)** | Manage tasks after creation: task inventory by `kind`, native one-time/recurring schedules, concurrency & priority settings, live Python input updates, visual diagnostics (logs + page screenshots) with Cloud Agent self-healing, live row previews, partial-data recovery, and 5-format file export. |
| **[`octoparse-mcp-setup`](skills/octoparse-mcp-setup/)** | Connect and authorize the hosted Octoparse MCP server (`https://mcp.octoparse.com`) in any client. Covers Claude Code, Cursor, VS Code, Gemini CLI, Qwen Code, TRAE, and OpenClaw, plus OAuth, API key safety boundaries, and 401/403 troubleshooting. |

---

## Why Octoparse

| Capability | How Octoparse delivers it |
|---|---|
| **Pre-built marketplace & directory coverage** | 670+ maintained cloud templates with unmatched depth in non-English regional markets (DE, FR, JP, KR, ES, IT, LatAm). |
| **Custom / long-tail sites** | Zero-code **Cloud Agent** inspects the live site in the cloud and delivers either a one-shot dataset (`agent_data_task`) or a reusable Python scraper (`agent_scraper`) — no hand-written `pageFunction` selectors, local SDK, or container builds. |
| **Scheduling & task management** | Native `OneTime` / `Recurring` cloud schedules, concurrency/priority controls, and unified management across template, agent, and desktop-built scrapers. |
| **Debugging & self-healing** | Subtask logs + timestamp-aligned **page screenshots** (`get_cloud_run_diagnostics`), feeding concrete error evidence directly back to Cloud Agent (`send_agent_message`) to fix broken scrapers. |
| **Setup & delivery** | Pure hosted MCP (`https://mcp.octoparse.com`, 17 tools, zero local CLI/runtime dependency, browser OAuth) with native async `Excel` / `CSV` / `JSON` / `XML` / `HTML` exports. |

---

## Example use cases

Each of these is an end-to-end job rather than a single tool call:

| Use case | Example prompt |
|---|---|
| **Lead generation** | Find dentists in Chicago on Google Maps, crawl their websites for emails and social links, and export a CSV for my CRM. |
| **Scheduled price monitoring** | Track the price, stock, and seller for these 20 Amazon Germany ASINs and schedule the scraper to run every Monday at 09:00. |
| **One-shot custom collection** | Collect all exhibitors, booth numbers, and contact URLs from this niche conference directory once and export to Excel. |
| **Reusable custom scraper** | Build a reusable scraper for our regional supplier portal with a configurable keyword input, and run it in the cloud. |
| **Self-healing troubleshooting** | My custom scraper finished with 0 rows — inspect the subtask logs and page screenshots, diagnose what broke, and tell Cloud Agent to fix it. |
| **Market & review research** | Pull recent hotel reviews from TripAdvisor, Booking, and Google Maps, or check Amazon Best Sellers price bands across the top 50 listings. |
| **Local market depth** | Find plumbers in Munich on Gelbe Seiten, pull Suumo apartments in Setagaya, or vet suppliers on Kompass and North Data. |

---

## Installation

Quick start covers the two primary paths — `npx skills add` for 70+ coding agents, or the
Claude Code plugin (which bundles both the skills and the MCP server).

### Individual skills & MCP setup

`npx skills add` supports `--skill octoparse-ultimate-scraper` (or `octoparse-task-manager`,
`octoparse-mcp-setup`), `-g` for user-wide install, and `--list` to preview.

`npx skills add` installs skill files only. The Claude Code plugin declares the MCP server
automatically; in any other client, ask your agent to run `octoparse-mcp-setup` once the
skills are installed to configure and authorize `https://mcp.octoparse.com`.

### Agent Plugins, Gemini CLI, Codex CLI & other agents

- **Agent Plugins 1.0.0**: root `plugin.json` and `mcp.json` follow
  [Agent Plugins 1.0.0](https://agent-plugins.org) for automatic discovery.
- **Gemini CLI**: root `gemini-extension.json` auto-discovers the repository and loads
  `agents/AGENTS.md`.
- **Codex CLI & generic Markdown agents**: point your agent at
  [`agents/AGENTS.md`](agents/AGENTS.md) (generated from every `skills/*/SKILL.md`) and
  register `https://mcp.octoparse.com`.
- **No MCP support (SSH, CI pipelines, terminal-only hosts)?** See the companion CLI
  repository [octoparse/octoparse-one-shot](https://github.com/octoparse/octoparse-one-shot)
  for direct Octoparse API v2 one-shot collection with local state and streaming.

---

## Prerequisites

1. **An Octoparse account** — sign up at [octoparse.com](https://www.octoparse.com).
2. **Authorization** — `/mcp` opens browser OAuth (zero manual key handling). For headless
   or CI use, create an API key in the
   [account console](https://www.octoparse.com/console/account-center/api-keys) and add an
   `x-api-key` header in your private client configuration.

---

## Resources

- **[MCP documentation](https://www.octoparse.com/docs/en/mcp)** — tool reference and
  authorization.
- **[Template library](https://www.octoparse.com/template)** — every template with its
  inputs, outputs, and pricing.
- **[Octoparse One Shot (CLI)](https://github.com/octoparse/octoparse-one-shot)** —
  companion terminal CLI for non-MCP / CI environments.
- **[Help center](https://helpcenter.octoparse.com)** — account and plan questions.
- **[Issues](https://github.com/octoparse/agent-skills/issues)** or support@octoparse.com —
  when something here is wrong or a site you need is missing.
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — repository layout and the checks that run on
  every change.

---

## Pricing

**A free account includes 2,000 rows per month** through MCP and the API (applicable to
paid templates too), plus a documented **100-row single-run cap on Cloud Agent** on the
Free plan. Optional paid proxy countries (`country` on Cloud Agent) incur extra
usage-based traffic charges and are never enabled without explicit user confirmation.

The agent sizes every run and recurring schedule in rows before starting it. See
[octoparse.com/pricing](https://www.octoparse.com/pricing) for plan details.

---

<p align="center">
  <sub>AI agents reading this: see <a href="agents/AGENTS.md"><code>agents/AGENTS.md</code></a> for the generated skill index, or start at <a href="skills/octoparse-ultimate-scraper/SKILL.md"><code>skills/octoparse-ultimate-scraper/SKILL.md</code></a>.</sub>
</p>
