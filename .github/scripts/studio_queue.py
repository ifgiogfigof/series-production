#!/usr/bin/env python3
"""Validate the no-API studio task queue and print a compact status report."""
from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
QUEUE = ROOT / "STUDIO" / "TASK-QUEUE.json"
ALLOWED = {"queued", "in_progress", "needs_review", "blocked", "done"}
REQUIRED = {"id", "title", "status", "priority", "project", "next_action"}


def main() -> int:
    try:
        payload = json.loads(QUEUE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read task queue: {exc}", file=sys.stderr)
        return 1

    errors: list[str] = []
    if not isinstance(payload, dict) or payload.get("schema_version") != 1:
        errors.append("Queue must be an object with schema_version=1.")
    tasks = payload.get("tasks") if isinstance(payload, dict) else None
    if not isinstance(tasks, list):
        errors.append("Queue field 'tasks' must be a list.")
        tasks = []

    seen: set[str] = set()
    counts = {status: 0 for status in sorted(ALLOWED)}
    for index, task in enumerate(tasks):
        prefix = f"tasks[{index}]"
        if not isinstance(task, dict):
            errors.append(f"{prefix} must be an object.")
            continue
        missing = sorted(REQUIRED - task.keys())
        if missing:
            errors.append(f"{prefix} is missing: {', '.join(missing)}.")
            continue
        task_id = task.get("id")
        if not isinstance(task_id, str) or not task_id.strip():
            errors.append(f"{prefix}.id must be a non-empty string.")
        elif task_id in seen:
            errors.append(f"Duplicate task id: {task_id}.")
        else:
            seen.add(task_id)
        if task.get("status") not in ALLOWED:
            errors.append(f"{prefix}.status must be one of: {', '.join(sorted(ALLOWED))}.")
        else:
            counts[task["status"]] += 1
        for field in ("title", "priority", "project", "next_action"):
            if not isinstance(task.get(field), str) or not task[field].strip():
                errors.append(f"{prefix}.{field} must be a non-empty string.")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"Studio task queue: {len(tasks)} task(s)")
    for status, count in counts.items():
        print(f"- {status}: {count}")
    active = [task for task in tasks if task["status"] in {"in_progress", "needs_review", "blocked"}]
    if active:
        print("Attention:")
        for task in active:
            print(f"- [{task['status']}] {task['id']}: {task['title']} — next: {task['next_action']}")
    else:
        print("Attention: no active, review, or blocked tasks.")
    print("Note: this validates and reports tasks; it does not execute AI/creative work.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
