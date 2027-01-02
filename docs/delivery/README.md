# KEN Delivery Pack

**Purpose:** Canonical delivery-stage specification for turning KEN from an engineering prototype into a bounded, supportable release for the maintainer and external users.

**Repository:** https://github.com/D8v1d777/KEN-Ai-agent  
**Delivery-pack branch:** `main`  
**Repository snapshot inspected:** 2027-01-02; starting main commit `ebd2ef182bc6d9fa66a3f45ec4e1d721cb07a148`  
**Pack status:** Published specifications; implementation status NOT VERIFIED by this documentation pack.

## Read order

1. [Release delivery roadmap](RELEASE_DELIVERY_ROADMAP.md) — canonical release stages, task breakdown, evidence gates, acceptance and fallbacks.
2. [Thinking-mode mathematical model](THINKING_MODE_MATHEMATICAL_SPEC.md) — inspectable decision and test-selection equations; no fake probabilities.
3. [Device interoperability specification](DEVICE_INTEROPERABILITY_SPEC.md) — scoped Wi-Fi, Bluetooth LE, NFC, Matter and other adapter design.
4. [Simulation and challenge lab](SIMULATION_CHALLENGE_LAB.md) — no-login training/simulation environments and deterministic challenge curriculum.
5. [Product UI design brief](PRODUCT_UI_DESIGN_BRIEF.md) — Google Assistant conversation patterns with a colourful, doodly KEN identity and accessibility requirements.
6. [Research source register](RESEARCH_SOURCE_REGISTER.md) — primary sources, scientific papers, standards and exactly what each supports.
7. [Delivery execution protocol](DELIVERY_EXECUTION_PROTOCOL.md) — status vocabulary, task readiness, proof standards, safe fallbacks and completion rules.
8. [Claude delivery execution mission](CLAUDE_DELIVERY_EXECUTION_MISSION.md) — copy-ready, repository-aware execution instructions.

## Critical repository reality

The connected GitHub repository's `main` branch was inspected before this pack was written. At the starting commit above, its root contained project contracts, mission documents, benchmark and documentation folders, plus `tools/check_project_contract.py`; the root listing did not contain the KEN runtime source/test tree described in the local engineering reports. The reported implementation branch `feat/ken-agentic-next-generation` at `ed423b6d2b9ab3d2c4c1c43207aea4c730d3eb84` was not present in the remote branch listing returned by GitHub.

Therefore:

- This `main` branch is being used as a **specification and handoff store**, as requested.
- It is **not verified as a runnable clone of the current local KEN implementation**.
- Do not replace the existing local working tree with this specification clone.
- Claude Code must keep the existing local implementation checkout, verify its branch/HEAD/status, and use a separate clone of this `main` branch only to read the delivery packet.
- The release state remains **NOT RELEASE READY / NOT YET VERIFIED** until the implementation checkout passes the release gates in the roadmap.

## Non-negotiable interpretation

A task in a roadmap is not an implemented feature. A citation proves only that the cited source exists and supports the inspected claim. A formula is a design method, not proof of implementation or calibration. A simulator validates only the simulated path. A unit test is not an integration test; an integration test is not real-device qualification. No release claim may exceed the narrowest evidence actually obtained.

The goal is a reliable, explainable, local-first technical diagnostic assistant with an attractive multimodal interface and carefully scoped device integrations—not an unrestricted wireless scanner, arbitrary remote-control tool, general-purpose autonomous repair agent or claim of AGI.
