# Ken — Counters and Fallbacks

This file defines Ken's runtime counters and fallback mechanisms. Counters measure health and trigger fallbacks; fallbacks keep Ken operating safely when a skill, model, or path degrades. Every counter is recorded in `MEMORY.md`; every fallback is tested before merge.

## Counter categories

| Counter group | Counters | Purpose |
|---------------|----------|---------|
| Interpretation | `symptoms_interpreted`, `interpretation_confidence_avg`, `interpretation_fallbacks` | T1 health |
| Planning | `plans_generated`, `plan_checks_avg`, `plan_pivots`, `plan_abandoned` | T2 health |
| Execution | `probes_run`, `probes_safe`, `probes_blocked`, `probe_failures` | T3 safety |
| Reasoning | `reflections_per_case`, `confidence_updates`, `hypothesis_pivots`, `reflection_stalls`, `backtracks_triggered`, `self_corrections`, `uncertainty_flags` | T4 soundness |
| Resolution | `resolutions_applied`, `resolutions_guided`, `escalations_issued`, `resolution_success_rate` | T5 outcomes |
| Recall | `recalls_performed`, `cache_hits`, `source_misses`, `traceability_rate` | T6 fidelity |
| Voice (opt-in) | `stt_requests`, `stt_confidence_avg`, `stt_fallbacks_to_text`, `tts_requests`, `tts_failures`, `tts_fallbacks_to_text` | V1/V2 health |
| i18n | `locales_loaded`, `string_misses`, `fallback_to_en` | L1 coverage |
| System | `cold_start_ms`, `diagnostic_turn_median_ms`, `ram_baseline_mb`, `ram_loaded_mb` | NF-04/NF-05 |

## Fallback rules (binding)

### F-01 — Interpretation failure
**Trigger:** T1 confidence below threshold or parser error.
**Fallback:** Rule-based keyword/domain matcher. If unresolved after 2 attempts → escalate to "contact a technician" with symptom summary.
**Counter:** `interpretation_fallbacks` increments.

### F-02 — Planner uncertainty
**Trigger:** T2 cannot order checks or hypothesis confidence stalls.
**Fallback:** Static cheapest-first, safest-first checklist from the knowledge base. Log `plan_pivots` or `plan_abandoned`.
**Counter:** `plan_pivots` / `plan_abandoned` increments.

### F-03 — Unsafe or failed probe
**Trigger:** T3 probe blocked by safety policy or returns error.
**Fallback:** Skip probe, log block reason, proceed to next safest check. If no safe path remains → escalate.
**Counter:** `probes_blocked` / `probe_failures` increments.

### F-04 — Reasoning stall
**Trigger:** T4 confidence does not increase after N reflections.
**Fallback:** Revert to last known-good hypothesis; request one additional user observation; if still stalled → escalate with rationale.
**Counter:** `reflection_stalls` increments.

### F-05 — No known resolution
**Trigger:** T5 has no safe fix or guidance for the confirmed hypothesis.
**Fallback:** Verified escalation: "contact a technician" with symptom summary, evidence gathered, and recommended technician type.
**Counter:** `escalations_issued` increments.

### F-06 — Real-data miss
**Trigger:** T6 lookup returns no source-traceable fact.
**Fallback:** Return "no real-data evidence found" — never guess. Offer escalation path.
**Counter:** `source_misses` increments; `traceability_rate` recalculated.

### F-07 — Voice failure (opt-in)
**Trigger:** STT or TTS error.
**Fallback:** Fall back to text input/output. Never block diagnosis on voice failure.
**Counter:** `stt_fallbacks_to_text` / `tts_fallbacks_to_text` increments.

### F-08 — Missing localized string
**Trigger:** i18n bundle lacks a string for the active locale.
**Fallback:** Fall back to English bundle; log miss.
**Counter:** `string_misses` / `fallback_to_en` increments.

### F-09 — Resource pressure
**Trigger:** RAM or latency exceeds NF-04/NF-05 targets.
**Fallback:** Unload idle model/voice components; reduce knowledge-base index size; degrade to text-only mode.
**Counter:** `ram_loaded_mb` / `diagnostic_turn_median_ms` monitored; regression blocks merge.

## Counter recording

Every diagnostic turn writes a record to `MEMORY.md` (append-only during a session, summarized on close) containing:
- Case ID, symptom, domain
- Counters touched before/after
- Fallbacks triggered (F-01…F-09)
- Final verdict: resolved / guided / escalated
- Traceability: source IDs for every fact used
