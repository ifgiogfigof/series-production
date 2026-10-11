#!/usr/bin/env python3
"""Read-only structural checks for the series-production project archive."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
CORE_DOCS = ("CANON.md", "LOG.md", "HANDOFF.md")
STUDIO_DOCS = (
    "SONECHKO.md",
    "HANDOFF-2026-09-27.md",
    "STUDIO/README.md",
    "STUDIO/STAFF.md",
    "STUDIO/WORKFLOW.md",
    "STUDIO/RULES.md",
    "STUDIO/LOG.md",
)
PROJECT_ROOTS = ("Серіали", "Статичні-проєкти")


def main() -> int:
    errors: list[str] = []
    checked = 0

    for relative in STUDIO_DOCS:
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"Required studio memory file is missing: {relative}")
        elif not path.read_text(encoding="utf-8").strip():
            errors.append(f"Required studio memory file is empty: {relative}")
        else:
            checked += 1

    for root_name in PROJECT_ROOTS:
        project_root = ROOT / root_name
        if not project_root.is_dir():
            errors.append(f"Project root is missing: {root_name}/")
            continue

        for project_dir in sorted(p for p in project_root.iterdir() if p.is_dir()):
            present = [name for name in CORE_DOCS if (project_dir / name).is_file()]
            # Ignore non-project folders and folders that contain no project memory files.
            if not present:
                continue

            for name in CORE_DOCS:
                path = project_dir / name
                relative = path.relative_to(ROOT).as_posix()
                if not path.is_file():
                    errors.append(
                        f"Incomplete project memory in {project_dir.relative_to(ROOT).as_posix()}: "
                        f"missing {name}"
                    )
                elif not path.read_text(encoding="utf-8").strip():
                    errors.append(f"Project memory file is empty: {relative}")
                else:
                    checked += 1

    if errors:
        print("STUDIO GUARD: FAILED")
        for error in errors:
            print(f" - {error}")
        return 1

    print(f"STUDIO GUARD: PASS — {checked} required/project memory files checked.")
    print("This check validates file presence and non-empty content; it does not judge story canon.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
