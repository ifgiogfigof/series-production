# Studio checkpoints

GitHub Actions creates a repository-state checkpoint daily and on manual dispatch.

Each checkpoint records:
- the exact repository commit used as its recovery anchor;
- which project memory files were found;
- SHA-256 hashes of each available `CANON.md`, `LOG.md`, and `HANDOFF.md`;
- a short excerpt from each project's handoff;
- a minimal recovery procedure and explicit limitations.

## What this does not do

This is a no-API mechanism. It does not run an AI model, summarize a ChatGPT conversation, inspect uncommitted text, or review video files. It cannot detect that a ChatGPT session is closing. The checkpoint is therefore a durable repository recovery aid, not a replacement for updating project LOG/HANDOFF after a meaningful work stage.

To create one immediately, open **Actions → Studio Checkpoint → Run workflow**. The daily schedule is a fallback, not a promise of exact execution time.
