# KEN Task 021 — Windows Adapter Live Integration Qualification

**Status:** Newly authored specification; it did not previously exist as a numbered task in the repository.
**Purpose:** Qualify one already-implemented, read-only Windows adapter capability on the actual Windows host.
**Mode:** Local/offline-capable after packet transfer.
**Scope:** One existing adapter capability; no feature expansion.

## Packet files

- TASK_021_SPEC.md — controlling requirements and acceptance criteria.
- TASK_021_EXECUTION_PROMPT.md — Claude Code execution instructions.
- TASK_021_LAUNCHER_PROMPT.txt — local-only packet setup and launch instructions.
- TASK_021_ACCEPTANCE_MATRIX.md — evidence classifications and pass criteria.
- TASK_021_EVIDENCE_REPORT_TEMPLATE.md — final report structure.
- TASK_021_SHA256SUMS.txt — integrity manifest for the packet files (not self-checksummed).

The local KEN repository's AGENTS.md and CLAUDE.md remain controlling.

## Local/offline setup

Do not clone or fetch this task branch. The operator supplies a ZIP packet directly.

1. Download the supplied ZIP while connected to the file-transfer channel.
2. Extract it to a separate directory, preferably C:\Users\Administrator\ken-task-021-spec.
3. Use C:\Users\Administrator\ken-task-021-spec\TASK_021 as the task source.
4. Verify each file using Get-FileHash -Algorithm SHA256 and TASK_021_SHA256SUMS.txt.
5. The machine can then be disconnected. Task 021 does not require network access.

Never extract over, replace, reset, or switch the KEN implementation workspace at C:\Users\Administrator\ken.
