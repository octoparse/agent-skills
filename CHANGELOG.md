# Changelog

Claude Code delivers updates only when the manifest `version` changes — pushing commits
without bumping it has no effect, and `/plugin update` will report "already at the latest
version". Every user-visible change therefore needs an entry and a bump.

## 3.0.0 (2026-12-30)

Aligns the repository with the 17-tool hosted Octoparse MCP server (`https://mcp.octoparse.com`), official Octoparse Docs (`docs.octoparse.com/en/mcp`), and brand terminology. Organizes the plugin into 3 non-overlapping skills: `octoparse-ultimate-scraper`, `octoparse-task-manager`, and `octoparse-mcp-setup`.

### Added

- **Cloud Agent guide (`references/cloud-agent.md` inside `octoparse-ultimate-scraper`).** Covers **Quick Run** (`create_agent_data_task`) and **Build & Run** (`create_agent_scraper`), cold-start (up to ~240s) and 5-minute warm-window expectations, plan-first scope alignment, explicit paid-proxy (`country`, residential proxy credits) consent, cursor-based polling (`get_agent_progress`), multi-turn steering and `resume: true` (`send_agent_message`), untrusted-data hygiene, mandatory partial-data recovery, and `cancel_agent_run`.
- **`octoparse-task-manager` skill.** Covers task inventory by `kind` (`list_tasks`), scraper configuration and `timeZoneOffset` (`get_scraper`), `OneTime` and `Recurring` schedules (Standard plan and above), cloud settings and Python `agent_scraper` input updates (`update_scraper`), cloud run control (`start_cloud_run`, `stop_cloud_run`, `list_cloud_runs`), subtask log and page screenshot diagnostics (`list_cloud_run_subtasks`, `get_cloud_run_diagnostics`) feeding fixes back to Cloud Agent, live row previews, partial-data recovery, and 5-format async file exports.
- **Native 5-format cloud file export.** `get_data` covers inline row reads (`offset`, `size`) and async full-file exports (`Excel`, `CSV`, `JSON`, `XML`, `HTML`) via `subscribeId`, with public `fileUrl` handling and `Obselete` recovery.
- **Multi-agent discovery and anti-drift checks.** Added `gemini-extension.json`, generated `agents/AGENTS.md`, and `scripts/sync_agents_md.py` enforced in CI alongside 5-place manifest version checks.

### Changed

- **Migrated all skills, references, workflow guides, and evals to the 17-tool MCP contract:**
  - `search_templates(id/slug)` split into `search_templates(query, limit)` and `get_template(templateId | templateName)`.
  - `execute_task` renamed to `create_template_scraper` (24-hour `isReplayed` idempotency).
  - `search_tasks` renamed to `list_tasks` (`kind`, `taskIds`, `latestCloudRun`, `cloudAgent`, `Unexecuted` status).
  - `get_task_status` replaced by `list_cloud_runs`, `get_scraper`, and `get_agent_progress`.
  - `start_or_stop_task` split into `start_cloud_run` and `stop_cloud_run`.
  - `export_data` replaced by `get_data` (`lotNo` optional, `offset` and `size`, native file export).
- **Corrected authentication, billing, and terminology against Octoparse Docs and brand facts:**
  - Fixed API key header from `x-api-key` to `Authorization: Bearer YOUR_API_KEY` (`op_sk_...` key) and updated API Keys console URL to `https://www.octoparse.com/console/open-platform/api-keys` and MCP docs URL to `https://docs.octoparse.com/en/mcp`.
  - Updated client matrix in `octoparse-mcp-setup` for Codex, Antigravity, native OpenClaw Streamable HTTP, ChatGPT, Claude, Gemini, Grok, 300 req/min rate limits, `Mcp-Session-Id` recovery, and Cursor's 17-tool count.
  - Updated billing rules for Free (2,000 rows/month, 100 rows/run), Basic ($19/month, 10,000 rows/month), Standard+ (unlimited rows and scheduled cloud runs), pay-per-result templates at $2 per 1,000 rows or higher charging from credits, and Build & Run vs. Quick Run credit usage.
  - Standardized terminology: 680+ templates in the Template Gallery, Octoparse Desktop, Cloud Agent Quick Run and Build & Run, and separate Data Hub MCP (`https://mcp-v2.octoparse.com`).
- **Clear `web_fetch` boundary.** Single-page static reading stays with standard web fetch; Octoparse handles multi-page, structured, dynamic/protected, and reusable jobs.
- **Uncovered sites route to Cloud Agent.** Preserves strict honesty about Template Gallery gaps while routing uncovered sites to Quick Run or Build & Run instead of stopping.

### Removed

- **Removed the retired dataset capability** (`references/dataset-capability.md` and all references to `describe_ecommerce_dataset`, `ecommerce_data_task`, and `query_collected_reviews`). Uncovered marketplaces such as Temu and TikTok Shop route to Cloud Agent (or the separate Data Hub MCP where Data Hub Apps apply).

## 2.3.0 — 2026-08-12

### Added

- **The tasks you configured in Octoparse yourself are now reachable.** `search_tasks`
  returns the whole account, not only what MCP created, so the agent can find a task you
  built in the client, export what it already collected, or start a fresh run. Exporting a
  finished lot costs nothing; starting a run bills like any other.

### Fixed

- The agent no longer filters `search_tasks` by `status` when looking for your work. A
  configured task that has never run reports `Ready`, which no filter value matches, so
  filtering hid exactly the tasks people ask about.
- `collectedRows` is not trusted on a task that ran before the session. A completed task
  returned `0` alongside a valid lot; row counts come from the export now.

## 2.2.0 — 2026-08-12

**Action required if you installed 2.1.0 or earlier in Claude Code.** The plugin and the
marketplace were both named `octoparse`, so installing meant typing
`/plugin install octoparse@octoparse`. Remove the old entry and reinstall:

```
/plugin marketplace add octoparse/agent-skills
/plugin install octoparse@octoparse-agent-skills
```

### Changed

- The marketplace is now `octoparse-agent-skills`, and the plugin inside it is `octoparse`.
  One marketplace, one plugin: every official Octoparse capability an agent can use arrives
  through this single install, so nothing has to be discovered or installed twice as more
  skills ship. Nothing about the skills themselves changed.
- `support@octoparse.com` is published in the manifests, so the plugin listing carries a
  way to reach us.
- README: the overview leads with the data an agent can reach, install instructions are
  corrected against the actual CLI syntax, and the free quota is described as a quota
  rather than a tier.

## 2.1.0 — 2026-08-11

Corrections and hardening on top of 2.0.0. **Update if you installed at any point during
the 2.0.0 window**: two of these change the advice the agent gives you.

### Fixed

- **Free allowance is 2,000 rows per month, not per week.** The earlier figure was four
  times too generous, so cost estimates and suggested schedules were wrong. Cadence advice
  is recalculated — most daily schedules do not fit a free account.
- **The agent no longer handles your API key.** It prints instructions and waits; it will
  not accept a key pasted into the conversation, and will not write one to a file, a
  command argument, or an environment variable on your behalf.
- Removed 369 hardcoded prices. Pricing is read live from the service at run time, so
  quotes stay correct across repricing.

### Changed

- Positioned as Octoparse's collection capability rather than a template picker, with
  templates, managed datasets, and planned agent-generated tasks as parallel paths.
- Cost is expressed in rows rather than dollars, since the row allowance is what stops a
  run from completing.
- Seven per-client MCP configuration files collapsed into one, with a diagnosis order that
  resolves most symptoms before any client-specific detail matters.

### Added

- `scripts/check_evals.py` and a CI workflow covering curated references, eval
  consistency, skill frontmatter, manifest version agreement, and internal links.
- Template knowledge packs reconnected, keyed by template id, with the Google Maps
  one-location-per-task constraint now stated in the lead-generation guide.

## 2.0.0 — 2026-08-11

Rebuilt around a single entry-point skill covering the full template library.

### Removed

- `octoparse-lead-generation`, `octoparse-social-media-competitor-monitoring`, and
  `octoparse-link-template`. Their coverage is now inside `octoparse-ultimate-scraper`;
  evals were migrated and the chain-validation rules survive in `references/chaining.md`.

### Added

- `octoparse-ultimate-scraper` with nine workflow guides organised by user need rather
  than by the library's category tags.
- An execution contract verified against the live MCP service. Seven documented behaviours
  turned out not to match it, including local-only templates not being filtered from
  search results and `templateName` being a slug rather than a display name.
- Plugin manifests for both Agent Plugins 1.0.0 and Claude Code, and verified installation
  through skills.sh.

### Changed

- `octoparse-mcp-setup` narrowed from a seven-client configuration matrix to authorization
  and troubleshooting, since the plugin now declares the MCP server itself.
