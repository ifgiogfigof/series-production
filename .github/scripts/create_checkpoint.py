#!/usr/bin/env python3
"""Create a no-AI, repository-state checkpoint for the studio archive.

This captures GitHub repository state only. It cannot capture an external ChatGPT
conversation or inspect media files that have not been committed to the repository.
"""
from __future__ import annotations

import hashlib
import os
from datetime import datetime, timezone
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
PROJECT_ROOTS = ("Серіали", "Статичні-проєкти")
CORE_FILES = ("CANON.md", "LOG.md", "HANDOFF.md")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git_head() -> str:
    supplied = os.environ.get("GITHUB_SHA", "").strip()
    if supplied:
        return supplied
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def handoff_excerpt(path: Path, limit: int = 12) -> str:
    if not path.is_file():
        return "_No HANDOFF.md in this project; follow the project's own rules._"
    lines = [line.rstrip() for line in path.read_text(encoding="utf-8").splitlines()]
    useful = [line for line in lines if line.strip()]
    excerpt = useful[:limit]
    if len(useful) > limit:
        excerpt.append("… (excerpt only; use the file at the recorded commit for full context)")
    return "\n".join(f"> {line}" if line else ">" for line in excerpt)


def discover_projects() -> list[Path]:
    projects: list[Path] = []
    for root_name in PROJECT_ROOTS:
        parent = ROOT / root_name
        if not parent.is_dir():
            continue
        for folder in sorted(p for p in parent.iterdir() if p.is_dir()):
            if any((folder / name).is_file() for name in CORE_FILES):
                projects.append(folder)
    return projects


def main() -> int:
    output_dir = ROOT / "STUDIO" / "CHECKPOINTS"
    output_dir.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc)
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    repo = os.environ.get("GITHUB_REPOSITORY", "ifgiogfigof/series-production")
    commit = git_head()
    output = output_dir / f"checkpoint-{stamp}.md"

    lines = [
        f"# Studio repository checkpoint — {now.strftime('%Y-%m-%d %H:%M:%S UTC')}",
        "",
        "> Automated repository checkpoint. This is not a transcript of a ChatGPT session",
        "> and does not claim to capture uncommitted conversation context or unuploaded media.",
        "",
        "## Recovery anchor",
        "",
        f"- Repository: `{repo}`",
        f"- Captured commit: `{commit}`",
        f"- Commit URL: https://github.com/{repo}/commit/{commit}" if commit != "unknown" else "- Commit URL: unavailable",
        "- Canon rule: do not promote drafts to CANON without explicit producer approval.",
        "- Recovery order: `SONECHKO.md` → root handoff → project CANON/LOG/HANDOFF.",
        "",
        "## Project inventory",
        "",
    ]

    projects = discover_projects()
    if not projects:
        lines.append("_No project folders with core memory files were discovered._")
    for folder in projects:
        rel = folder.relative_to(ROOT).as_posix()
        lines.extend([f"### {rel}", ""])
        for name in CORE_FILES:
            path = folder / name
            if path.is_file():
                lines.append(f"- `{name}`: present; SHA-256 `{sha256(path)}`")
            else:
                lines.append(f"- `{name}`: MISSING")
        lines.extend(["", "**HANDOFF excerpt:**", "", handoff_excerpt(folder / "HANDOFF.md"), ""])

    lines.extend([
        "## Restore procedure",
        "",
        "1. Check out the captured commit above to inspect the exact repository state.",
        "2. Read the current root instructions and the selected project's full memory files.",
        "3. Compare this inventory with the latest checkpoint; never treat this report as proof that external media was reviewed.",
        "4. If a session ended without its last conversation being saved, recover from the last committed LOG/HANDOFF and explicitly mark any missing context.",
        "",
        "## Integrity notes",
        "",
        "- SHA-256 values identify the exact contents of each listed memory file at this checkpoint.",
        "- This generator is deterministic about what it reads but the timestamp and commit anchor vary per run.",
        "- No AI API, external service, or paid model is called.",
        "",
    ])
    output.write_text("\n".join(lines), encoding="utf-8")
    print(f"Created {output.relative_to(ROOT).as_posix()}")
    print(f"Projects indexed: {len(projects)}")
    print(f"Repository commit: {commit}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
