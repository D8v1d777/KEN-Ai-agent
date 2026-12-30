# KEN Task 021 — Windows Adapter Live Integration Qualification

**Status:** Newly authored specification; it did not previously exist as a numbered task in the repository.
**Purpose:** Qualify one already-implemented, read-only Windows adapter capability on the actual Windows host.
**Scope:** One existing capability; no feature expansion.

## Packet contents

- TASK_021_SPEC.md — controlling requirements and acceptance criteria.
- TASK_021_EXECUTION_PROMPT.md — exact Claude Code execution sequence.
- TASK_021_LAUNCHER_PROMPT.txt — fetch-only-from-main acquisition and execution prompt.
- TASK_021_ACCEPTANCE_MATRIX.md — evidence and pass/fail classifications.
- TASK_021_EVIDENCE_REPORT_TEMPLATE.md — mandatory final report.
- TASK_021_SHA256SUMS.txt — SHA-256 hashes for the six documents above (not self-checksummed).

## Source and work branches

Repository: https://github.com/D8v1d777/KEN-Ai-agent

Task packet location on **main**:
docs/qualification/task-021/

Implementation branch:
feat/ken-agentic-next-generation

The task packet must be read from main, but all KEN source inspection, tests and any permitted implementation work must remain on the existing local feature branch. Never merge main into the feature branch, switch branches, or use main as the implementation workspace.

## Acquisition

From the existing KEN working directory, verify the configured origin is this repository, then perform exactly one authorized, read-only content acquisition:

    git fetch --no-tags origin main

This updates FETCH_HEAD; it must not change the current branch, HEAD, index or working tree. Extract only docs/qualification/task-021/ from FETCH_HEAD into a separate staging directory using git archive. Do not clone the repository and do not fetch any other ref.

If the fetch is blocked or unavailable, stop and ask for the packet to be transferred. Do not attempt alternate network tools or workarounds.

## Offline execution

After the task packet has been extracted and its SHA-256 values verified, network access is not needed. Disconnect if required. Work only in the existing KEN workspace on feat/ken-agentic-next-generation.

## Honesty

Never invent code, capabilities, observations, command output, hardware measurements, test counts, source references or pass results. Mocks, fixtures, simulations, canned outputs and placeholders cannot count as live integration evidence.