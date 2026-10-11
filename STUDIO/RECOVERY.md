# Studio recovery and task queue

## Recovery order

1. Read SONECHKO.md.
2. Read the root handoff HANDOFF-2026-09-27.md.
3. Read the active project's current CANON.md, LOG.md, and HANDOFF.md (respect project-specific exceptions).
4. Inspect the latest checkpoint under STUDIO/CHECKPOINTS/.
5. Inspect STUDIO/TASK-QUEUE.json and the latest QA report artifact if one exists.
6. For a technical issue, inspect STUDIO/TECHNICAL-DEPARTMENT.md and the relevant section of STUDIO/GOOGLE-FLOW-TROUBLESHOOTING.md.
7. Resume only from committed facts. Mark missing conversation context as unknown rather than inventing it.

## Task queue

The queue is a durable list of tasks, not an AI dispatcher. Each task has a unique id, title, status, priority, project, and next_action. Allowed statuses: queued, in_progress, needs_review, blocked, done.

The validator checks structure and duplicate IDs. It does not execute creative tasks or modify project CANON/LOG/HANDOFF. Updates should be committed as ordinary reviewed changes.

## Technical incidents

Use the Studio Tech Support workflow to create a deterministic diagnostic checklist and download its report artifact. This does not automatically open a ticket with Google or change the state of Flow. Record actual tests and mark an incident fixed only after a repeat test passes. Never put passwords, cookies, tokens, payment information, or private media URLs into workflow inputs.

## Checkpoint boundary

A checkpoint stores repository state only. It cannot save an unsaved ChatGPT conversation, detect a ChatGPT session closing, or include video files that were never committed or supplied to the QA workflow.

## Video-ready event

When resuming a workflow where the producer reported a clip as ready, read STUDIO/VIDEO-READY-PROTOCOL.md and the latest project LOG/HANDOFF. Preserve the reported-ready status separately from technical QA; do not claim QA PASS unless an accessible file was actually checked. Respect special project file rules.
