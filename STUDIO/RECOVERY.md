# Studio recovery and task queue

## Recovery order

1. Read `SONECHKO.md`.
2. Read the root handoff `HANDOFF-2026-09-27.md`.
3. Read the active project's current `CANON.md`, `LOG.md`, and `HANDOFF.md` (respect project-specific exceptions).
4. Inspect the latest checkpoint under `STUDIO/CHECKPOINTS/`.
5. Inspect `STUDIO/TASK-QUEUE.json` and the latest QA report artifact if one exists.
6. Resume only from committed facts. Mark missing conversation context as unknown rather than inventing it.

## Task queue

The queue is a durable list of tasks, not an AI dispatcher. Each task has a unique `id`, `title`, `status`, `priority`, `project`, and `next_action`. Allowed statuses: `queued`, `in_progress`, `needs_review`, `blocked`, `done`.

The validator checks structure and duplicate IDs. It does not execute creative tasks or modify project CANON/LOG/HANDOFF. Updates should be committed as ordinary reviewed changes.

## Checkpoint boundary

A checkpoint stores repository state only. It cannot save an unsaved ChatGPT conversation, detect a ChatGPT session closing, or include video files that were never committed or supplied to the QA workflow.
