# Contributing

Notes for maintainers. User documentation lives in [README.md](README.md).

## Layout

```text
├── plugin.json / mcp.json              Agent Plugins 1.0.0 manifests
├── .claude-plugin/ + .mcp.json         Claude Code manifests
├── gemini-extension.json               Gemini CLI extension manifest
├── agents/AGENTS.md                    generated skill index (Codex, Gemini, Markdown agents)
├── skills/
│   ├── octoparse-ultimate-scraper/
│   │   ├── SKILL.md                    unified routing and template execution contract
│   │   └── references/
│   │       ├── template-index.md       flat lookup of live cloud templates by platform
│   │       ├── cloud-agent.md          Cloud Agent Quick Run and Build & Run guide
│   │       ├── gotchas.md              execution, billing, and catalog traps
│   │       ├── chaining.md             multi-template chaining rules
│   │       └── workflows/              11 need-shaped domain guides
│   ├── octoparse-task-manager/
│   │   └── SKILL.md                    scheduling, run control, diagnostics, recovery, export
│   └── octoparse-mcp-setup/
│       ├── SKILL.md                    MCP connection and authentication
│       └── references/clients.md       per-client config paths and quirks
├── evals/                              behavioural and trigger eval sets
├── data/catalog.json                   generated template routing projection
└── scripts/
    ├── build_catalog.py                build, validate, and list template candidates
    ├── check_evals.py                  eval-set consistency checks
    ├── sync_agents_md.py               generate and verify agents/AGENTS.md
    └── package_web_bundles.py          build dist/*.zip and web prompt for releases
```

We maintain manifests for Agent Plugins 1.0.0, Claude Code, and Gemini CLI because each ecosystem reads its own file. All three share `skills/`, so only version and description metadata overlap. Keep versions identical across all five manifest fields on every release.

## Generated versus curated

`data/catalog.json` is a generated routing projection (id, name, category, language, execution mode, price). Never edit it by hand.

Input and output schemas stay out of the catalog. The MCP server serves authoritative schemas at run time, and a checked-in copy would drift. Skills fetch live schemas via `get_template` before building any parameters.

Curated choices (which template fits a need, which chains hold up, and what to avoid) live in the workflow guides and join to the catalog by `template_id`.

```bash
python3 scripts/build_catalog.py build --snapshot <dir>   # regenerate from upstream
python3 scripts/build_catalog.py validate                 # verify curated ids resolve
python3 scripts/build_catalog.py candidates --need lead-generation --all-languages
```

## Validation

Every curated recommendation carries an `<!-- id:NNNN -->` marker. `validate` re-checks every marker against `data/catalog.json` and fails if a referenced template is removed, enters maintenance, or switches to local-only. It also flags table rows whose displayed id drifts from its marker.

Run these checks after any catalog rebuild, skill edit, or workflow edit:

```bash
python3 scripts/build_catalog.py validate   # curated ids still resolve
python3 scripts/check_evals.py              # eval sets stay consistent
python3 scripts/sync_agents_md.py --check   # agents/AGENTS.md matches skill frontmatter
claude plugin validate .                    # Claude Code manifest
```

`.github/workflows/validate.yml` runs the first three checks on every push and pull request, plus skill frontmatter checks, JSON parsing and 5-way manifest version checks, and internal link resolution across `skills/`.

CI does not run behavioural evals against live accounts because live runs require an authorized MCP session and consume row or credit budget. `check_evals.py` checks static integrity: no missing reference paths, no unknown template ids, at least two assertions per behavioural case, and enough negative trigger cases. Run behavioural evals manually against an authorized MCP connection before releasing.

## Writing workflow guides

Guides are organized by user goal, not by upstream category tags. Tags describe where data comes from, and one user goal often spans several tags. `NEEDS` in `scripts/build_catalog.py` defines the mapping used to generate curation worksheets.

Each guide should include:

- a first step that narrows by intent, then by market
- a curated shortlist showing the account tier gate, without hardcoded prices that decay
- verified chains only, confirming that upstream field types match downstream inputs and are populated
- an explicit **Do not** section covering common mistakes and failure modes
- an honest statement of what the Template Gallery does not cover (routing uncovered sites to Cloud Agent rather than forcing an unrelated template)

## Documenting behaviour

Agents act literally on instructions in `SKILL.md` and `references/`. Follow two rules:

- **Verify before documenting.** Behaviour inferred from docs can diverge from the live service. Confirm against live calls, and mark anything documented from schemas alone as unverified (see the verification note at the end of `gotchas.md`).
- **Never document unshipped APIs.** Do not write placeholder tool names or call sequences before a capability ships.

## Releasing

Claude Code delivers plugin updates only when the manifest `version` changes. Pushing commits without bumping `version` leaves `/plugin update` reporting "already at the latest version".

Before merging user-visible changes:

1. Bump `version` in all five places: `plugin.json`, `.claude-plugin/plugin.json`, both `metadata.version` and `plugins[0].version` in `.claude-plugin/marketplace.json`, and `gemini-extension.json`. CI fails if they disagree.
2. If any skill frontmatter changed, run `python3 scripts/sync_agents_md.py` to refresh `agents/AGENTS.md`.
3. Add a `CHANGELOG.md` entry using semantic versioning (MAJOR for removed or renamed skills, MINOR for new behaviour, PATCH for fixes). Call out changes that alter user advice such as billing or limits.
4. For GitHub Releases, run `python3 scripts/package_web_bundles.py` to build `dist/*.zip` and `dist/octoparse-web-instructions.md` and attach them to the release.

## Known limitations

- **Catalog snapshot versus live service.** `data/catalog.json` holds 666 live active cloud templates refreshed on 2026-12-30, with representative templates verified directly against live MCP `get_template` calls. Because the live Template Gallery updates continuously, always fetch live `inputSchema`, `apiEnabled`, `sourceTree`, and `pricing` from `get_template` at run time.
- **Account tier and remaining balance cannot be queried via MCP.** Tier markings come from the snapshot and can drift in either direction. Monthly row and credit balances are not queryable, so run sizing relies on estimates.
- **Behavioural evals do not run in CI.** `check_evals.py` checks static consistency only; live behavioural checks remain manual before a release.
