#!/usr/bin/env python3
"""Build upload-ready skill ZIP archives and a single-file web prompt under dist/.

Produces:
- dist/<skill-name>.zip          Uploadable bundles for Claude Skills (excludes evals/)
- dist/octoparse-web-instructions.md   Single-file prompt for Gemini Gems and ChatGPT/Claude Projects

Usage:
    python3 scripts/package_web_bundles.py
    python3 scripts/package_web_bundles.py --out dist
"""

from __future__ import annotations

import argparse
import pathlib
import zipfile

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
DEFAULT_OUT = REPO_ROOT / "dist"


def strip_frontmatter(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                return "\n".join(lines[idx + 1 :]).lstrip("\n")
    return text


def build_skill_zips(out_dir: pathlib.Path) -> list[pathlib.Path]:
    created: list[pathlib.Path] = []
    for skill_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            continue
        zip_path = out_dir / f"{skill_dir.name}.zip"
        with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for file_path in sorted(skill_dir.rglob("*")):
                if not file_path.is_file():
                    continue
                rel = file_path.relative_to(skill_dir)
                if rel.parts[0] == "evals" or file_path.name == ".DS_Store":
                    continue
                arcname = pathlib.Path(skill_dir.name) / rel
                info = zipfile.ZipInfo(arcname.as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                zf.writestr(info, file_path.read_bytes())
        created.append(zip_path)
    return created


def build_web_instructions(out_dir: pathlib.Path) -> pathlib.Path:
    """Assemble a single-file Markdown prompt for Gemini Gems and ChatGPT/Claude Projects."""
    sources = [
        SKILLS_DIR / "octoparse-ultimate-scraper" / "SKILL.md",
        SKILLS_DIR / "octoparse-ultimate-scraper" / "references" / "cloud-agent.md",
        SKILLS_DIR / "octoparse-task-manager" / "SKILL.md",
    ]
    parts = [
        "# Octoparse MCP Web Instructions",
        "",
        "Generated from `octoparse/agent-skills` for web and mobile AI assistants "
        "(Gemini Gems, ChatGPT Projects, Claude Projects) connected to "
        "`https://mcp.octoparse.com` over OAuth 2.1.",
        "",
        "If a section below points to a local reference file such as "
        "`references/workflows/...`, use `search_templates` and `get_template` "
        "directly instead of reading local disk paths.",
    ]
    for src in sources:
        body = strip_frontmatter(src.read_text(encoding="utf-8")).strip()
        parts.extend(["", "---", "", body])

    out_path = out_dir / "octoparse-web-instructions.md"
    out_path.write_text("\n".join(parts) + "\n", encoding="utf-8")
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=pathlib.Path, default=DEFAULT_OUT, help="Output directory")
    args = parser.parse_args()

    out_dir = args.out if args.out.is_absolute() else (REPO_ROOT / args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    zips = build_skill_zips(out_dir)
    web_doc = build_web_instructions(out_dir)

    for path in [*zips, web_doc]:
        size_kb = path.stat().st_size / 1024
        print(f"wrote {path.relative_to(REPO_ROOT)} ({size_kb:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
