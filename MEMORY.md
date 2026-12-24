# Ken — Memory: Runtime Counters and State Registry

This file holds Ken's runtime counters and per-case state.
It is the audit trail for anti-degradation (NF-09, C-07)
and anti-cheat (NF-10, C-08) enforcement.

## Session
- session_id: 4afe95e2
- cases_recorded: 1

## Counters (current session values)

| Counter | Value | Definition |
|---------|-------|------------|
| symptoms_interpreted | 1 | T1 invocations |
| interpretation_confidence_avg | 0.9 | Mean T1 confidence |
| interpretation_fallbacks | 0 | F-01 triggers |
| plans_generated | 1 | T2 invocations |
| plan_checks_avg | 5.0 | Mean checks per plan |
| plan_pivots | 0 | Plan pivots |
| plan_abandoned | 0 | Plans abandoned |
| probes_run | 2 | T3 probes executed |
| probes_safe | 2 | Safe probes |
| probes_blocked | 0 | Blocked by safety |
| probe_failures | 0 | Probe errors |
| reflections_per_case | 4 | T4 reflections |
| confidence_updates | 96 | Confidence updates |
| hypothesis_pivots | 1 | Hypothesis pivots |
| reflection_stalls | 0 | F-04 triggers |
| backtracks_triggered | 0 | Agentic backtracks triggered |
| self_corrections | 0 | Symptom re-interpretations |
| uncertainty_flags | 0 | High-uncertainty cases flagged |
| resolutions_applied | 0 | Safe fixes applied |
| resolutions_guided | 1 | User guidance given |
| escalations_issued | 0 | F-05 escalations |
| clarification_requests | 0 | User clarification requests |
| multi_signal_cases | 0 | Multi-signal symptom cases |
| resolution_success_rate | 0.0 | Resolved / total cases |
| recalls_performed | 1 | T6 lookups |
| cache_hits | 0 | KB cache hits |
| source_misses | 0 | F-06 triggers |
| traceability_rate | 1.0 | Source-traced facts / total facts |
| stt_requests | 0 | Voice input requests |
| stt_confidence_avg | 0.0 | Mean STT confidence |
| stt_fallbacks_to_text | 0 | F-07 STT fallback |
| tts_requests | 0 | Voice output requests |
| tts_failures | 0 | TTS errors |
| tts_fallbacks_to_text | 0 | F-07 TTS fallback |
| locales_loaded | 2 | i18n bundles loaded |
| string_misses | 0 | Missing strings |
| fallback_to_en | 0 | F-08 English fallback |
| cold_start_ms | 0 | Last cold-start time |
| diagnostic_turn_median_ms | 16 | Median turn time |
| ram_baseline_mb | 0 | Baseline RAM |
| ram_loaded_mb | 0 | Loaded RAM |
| kb_records | 389 | Total KB records across domains |
| kb_domains | 14 | Number of KB domains |

## Case records (append-only this session)

# sim_level_100
- symptom: wifi extender not syncing with router Recurring fault that comes back after power cycles. Multiple symptoms at once, no error message. Hard multi-signal wifi issue.
- domain: wifi
- severity: medium
- verdict: guided
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 16
