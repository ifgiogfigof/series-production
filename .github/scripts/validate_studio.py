#!/usr/bin/env python3
"""Read-only structural checks for the series-production project archive."""

import ast
import json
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
    "STUDIO/AUTOMATION-ARCHITECTURE.md",
    "STUDIO/CHECKPOINTS/README.md",
    "STUDIO/TASK-QUEUE.json",
    "STUDIO/PRODUCTION-REPORT-TEMPLATE.md",
    "STUDIO/VIDEO-QA.md",
    "STUDIO/RECOVERY.md",
    "STUDIO/TECHNICAL-DEPARTMENT.md",
    "STUDIO/GOOGLE-FLOW-TROUBLESHOOTING.md",
)
AUTOMATION_FILES = (
    ".github/scripts/validate_studio.py",
    ".github/scripts/create_checkpoint.py",
    ".github/scripts/studio_queue.py",
    ".github/scripts/video_qa.py",
    ".github/scripts/tech_triage.py",
    ".github/scripts/test_tech_triage.py",
    ".github/workflows/studio-guard.yml",
    ".github/workflows/studio-checkpoint.yml",
    ".github/workflows/studio-video-qa.yml",
    ".github/workflows/studio-tech-support.yml",
)
PROJECT_ROOTS = ("Серіали", "Статичні-проєкти")
SPECIAL_PROJECTS = {
    # This biography project deliberately has no HANDOFF.md; its canon defines
    # a separate three-file schema that the generic project rule must not alter.
    "Фільми/Святослав-робочий-проєкт": ("CANON.md", "ІСТОРІЯ.md", "LOG.md"),
}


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

    for relative in AUTOMATION_FILES:
        path = ROOT / relative
        if not path.is_file():
            errors.append(f"Required automation file is missing: {relative}")
        elif path.suffix == ".py":
            try:
                ast.parse(path.read_text(encoding="utf-8"), filename=relative)
                checked += 1
            except (SyntaxError, UnicodeDecodeError) as exc:
                errors.append(f"Python syntax check failed for {relative}: {exc}")
        else:
            checked += 1

    queue_path = ROOT / "STUDIO" / "TASK-QUEUE.json"
    try:
        queue = json.loads(queue_path.read_text(encoding="utf-8"))
        if not isinstance(queue, dict) or queue.get("schema_version") != 1 or not isinstance(queue.get("tasks"), list):
            errors.append("STUDIO/TASK-QUEUE.json must have schema_version=1 and a tasks list.")
        else:
            checked += 1
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"Task queue JSON is invalid: {exc}")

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

    for relative, required_files in SPECIAL_PROJECTS.items():
        project_dir = ROOT / relative
        if not project_dir.is_dir():
            errors.append(f"Required special project directory is missing: {relative}/")
            continue
        for name in required_files:
            path = project_dir / name
            file_relative = path.relative_to(ROOT).as_posix()
            if not path.is_file():
                errors.append(f"Special project memory file is missing: {file_relative}")
            elif not path.read_text(encoding="utf-8").strip():
                errors.append(f"Special project memory file is empty: {file_relative}")
            else:
                checked += 1
        forbidden_handoff = project_dir / "HANDOFF.md"
        if forbidden_handoff.exists():
            errors.append(
                f"Special project structure forbids HANDOFF.md: "
                f"{forbidden_handoff.relative_to(ROOT).as_posix()}"
            )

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
