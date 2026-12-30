# KEN Task 021 — Windows Adapter Live Integration Qualification

**Status:** Newly authored task specification; it did not previously exist.
**Purpose:** Qualify one already-implemented, read-only Windows adapter capability on the actual Windows host.
**Mode:** Local/offline-capable after the packet has been acquired.
**Scope:** One existing adapter capability; no feature expansion.

## Packet files

- TASK_021_SPEC.md — controlling task requirements and acceptance criteria.
- TASK_021_EXECUTION_PROMPT.md — Claude Code execution instructions.
- TASK_021_ACCEPTANCE_MATRIX.md — evidence and result classifications.
- TASK_021_EVIDENCE_REPORT_TEMPLATE.md — final report structure.

The local KEN workspace's AGENTS.md and CLAUDE.md remain controlling. This task packet cannot weaken either.

## Repository and branch

Repository: https://github.com/D8v1d777/KEN-Ai-agent

Branch: docs/task-021-windows-adapter-qualification

Files: docs/qualification/task-021/

This is a documentation-only branch. It is not the user's local implementation branch. Do not use it as the KEN code workspace or switch the local KEN branch to it.

## Obtain for offline use

Cloning/fetching requires a network connection. It is impossible to fetch from GitHub while entirely offline. While connected, clone the packet into a separate staging directory:

    git clone --single-branch --branch docs/task-021-windows-adapter-qualification https://github.com/D8v1d777/KEN-Ai-agent.git C:\Users\Administrator\ken-task-021-spec

Then work offline using docs\qualification\task-021\ from that staging clone, or transfer the ZIP bundle supplied with this task packet. Never clone over, reset, replace, or switch the existing KEN workspace.

## Honesty requirement

Never invent code, observations, command output, hardware measurements, test counts, source references, or pass results. If the real Windows host or a required capability is unavailable, report BLOCKED or NOT TESTED. Mocks, fixtures, simulations, canned outputs, and placeholders cannot count as live integration evidence.