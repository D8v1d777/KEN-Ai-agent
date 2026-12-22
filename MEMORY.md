# Ken — Memory: Runtime Counters and State Registry

This file holds Ken's runtime counters and per-case state.
It is the audit trail for anti-degradation (NF-09, C-07)
and anti-cheat (NF-10, C-08) enforcement.

## Session
- session_id: 164613bf
- cases_recorded: 100

## Counters (current session values)

| Counter | Value | Definition |
|---------|-------|------------|
| symptoms_interpreted | 100 | T1 invocations |
| interpretation_confidence_avg | 0.696 | Mean T1 confidence |
| interpretation_fallbacks | 6 | F-01 triggers |
| plans_generated | 100 | T2 invocations |
| plan_checks_avg | 3.94 | Mean checks per plan |
| plan_pivots | 0 | Plan pivots |
| plan_abandoned | 0 | Plans abandoned |
| probes_run | 126 | T3 probes executed |
| probes_safe | 126 | Safe probes |
| probes_blocked | 0 | Blocked by safety |
| probe_failures | 0 | Probe errors |
| reflections_per_case | 180 | T4 reflections |
| confidence_updates | 2464 | Confidence updates |
| hypothesis_pivots | 90 | Hypothesis pivots |
| reflection_stalls | 180 | F-04 triggers |
| backtracks_triggered | 180 | Agentic backtracks triggered |
| self_corrections | 0 | Symptom re-interpretations |
| uncertainty_flags | 14 | High-uncertainty cases flagged |
| resolutions_applied | 86 | Safe fixes applied |
| resolutions_guided | 0 | User guidance given |
| escalations_issued | 0 | F-05 escalations |
| clarification_requests | 14 | User clarification requests |
| multi_signal_cases | 14 | Multi-signal symptom cases |
| resolution_success_rate | 0.0 | Resolved / total cases |
| recalls_performed | 100 | T6 lookups |
| cache_hits | 50 | KB cache hits |
| source_misses | 0 | F-06 triggers |
| traceability_rate | 1.0 | Source-traced facts / total facts |
| stt_requests | 0 | Voice input requests |
| stt_confidence_avg | 0.0 | Mean STT confidence |
| stt_fallbacks_to_text | 0 | F-07 STT fallback |
| tts_requests | 0 | Voice output requests |
| tts_failures | 0 | TTS errors |
| tts_fallbacks_to_text | 0 | F-07 TTS fallback |
| locales_loaded | 201 | i18n bundles loaded |
| string_misses | 0 | Missing strings |
| fallback_to_en | 0 | F-08 English fallback |
| cold_start_ms | 0 | Last cold-start time |
| diagnostic_turn_median_ms | 0 | Median turn time |
| ram_baseline_mb | 0 | Baseline RAM |
| ram_loaded_mb | 0 | Loaded RAM |

## Case records (append-only this session)

# sim_level_001
- symptom: my wifi is not working It happened right after I plugged it in. wifi issue only.
- domain: wifi
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 16

# sim_level_002
- symptom: phone won't charge when plugged in It happened right after I plugged it in. phone issue only.
- domain: phone
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_003
- symptom: tv red standby light blinks 6 times It happened right after I plugged it in. tv issue only.
- domain: tv
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_004
- symptom: laptop keyboard not typing It happened right after I plugged it in. laptop issue only.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_005
- symptom: smart doorbell not ringing phone It happened right after I plugged it in. iot issue only.
- domain: iot
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_006
- symptom: vpn connection keeps dropping It happened right after I plugged it in. networking issue only.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_007
- symptom: external hard drive not showing up It happened right after I plugged it in. peripheral issue only.
- domain: power
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_008
- symptom: power bank won't charge devices It happened right after I plugged it in. power issue only.
- domain: power
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_009
- symptom: screen has dead pixels It happened right after I plugged it in. display issue only.
- domain: tv
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_010
- symptom: sound cuts out intermittently It happened right after I plugged it in. audio issue only.
- domain: audio
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_011
- symptom: my wifi is not working It happened right after I plugged it in. wifi issue only.
- domain: wifi
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_012
- symptom: phone won't charge when plugged in It happened right after I plugged it in. phone issue only.
- domain: phone
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_013
- symptom: tv red standby light blinks 6 times It happened right after I plugged it in. tv issue only.
- domain: tv
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_014
- symptom: laptop keyboard not typing It happened right after I plugged it in. laptop issue only.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_015
- symptom: smart doorbell not ringing phone It happened right after I plugged it in. iot issue only.
- domain: iot
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_016
- symptom: vpn connection keeps dropping It happened right after I plugged it in. networking issue only.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_017
- symptom: external hard drive not showing up It happened right after I plugged it in. peripheral issue only.
- domain: power
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_018
- symptom: power bank won't charge devices It happened right after I plugged it in. power issue only.
- domain: power
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_019
- symptom: screen has dead pixels It happened right after I plugged it in. display issue only.
- domain: tv
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_020
- symptom: sound cuts out intermittently It happened right after I plugged it in. audio issue only.
- domain: audio
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_021
- symptom: my wifi is not working It worked yesterday but stopped this morning. wifi only.
- domain: wifi
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_022
- symptom: phone won't charge when plugged in It worked yesterday but stopped this morning. phone only.
- domain: phone
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 15

# sim_level_023
- symptom: tv red standby light blinks 6 times It worked yesterday but stopped this morning. tv only.
- domain: tv
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_024
- symptom: laptop keyboard not typing It worked yesterday but stopped this morning. laptop only.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_025
- symptom: smart doorbell not ringing phone It worked yesterday but stopped this morning. iot only.
- domain: iot
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_026
- symptom: vpn connection keeps dropping It worked yesterday but stopped this morning. networking only.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_027
- symptom: external hard drive not showing up It worked yesterday but stopped this morning. peripheral only.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_028
- symptom: power bank won't charge devices It worked yesterday but stopped this morning. power only.
- domain: power
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_029
- symptom: screen has dead pixels It worked yesterday but stopped this morning. display only.
- domain: tv
- severity: critical
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_030
- symptom: sound cuts out intermittently It worked yesterday but stopped this morning. audio only.
- domain: audio
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_031
- symptom: my wifi is not working It worked yesterday but stopped this morning. wifi only.
- domain: wifi
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_032
- symptom: phone won't charge when plugged in It worked yesterday but stopped this morning. phone only.
- domain: phone
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_033
- symptom: tv red standby light blinks 6 times It worked yesterday but stopped this morning. tv only.
- domain: tv
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_034
- symptom: laptop keyboard not typing It worked yesterday but stopped this morning. laptop only.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_035
- symptom: smart doorbell not ringing phone It worked yesterday but stopped this morning. iot only.
- domain: iot
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_036
- symptom: vpn connection keeps dropping It worked yesterday but stopped this morning. networking only.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_037
- symptom: external hard drive not showing up It worked yesterday but stopped this morning. peripheral only.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_038
- symptom: power bank won't charge devices It worked yesterday but stopped this morning. power only.
- domain: power
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_039
- symptom: screen has dead pixels It worked yesterday but stopped this morning. display only.
- domain: tv
- severity: critical
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_040
- symptom: sound cuts out intermittently It worked yesterday but stopped this morning. audio only.
- domain: audio
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_041
- symptom: my wifi is not working It happens sometimes but not always. I already restarted it once. wifi related.
- domain: wifi
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_042
- symptom: phone won't charge when plugged in It happens sometimes but not always. I already restarted it once. phone related.
- domain: phone
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_043
- symptom: tv red standby light blinks 6 times It happens sometimes but not always. I already restarted it once. tv related.
- domain: tv
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_044
- symptom: laptop keyboard not typing It happens sometimes but not always. I already restarted it once. laptop related.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_045
- symptom: smart doorbell not ringing phone It happens sometimes but not always. I already restarted it once. iot related.
- domain: iot
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_046
- symptom: vpn connection keeps dropping It happens sometimes but not always. I already restarted it once. networking related.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 15

# sim_level_047
- symptom: external hard drive not showing up It happens sometimes but not always. I already restarted it once. peripheral related.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_048
- symptom: power bank won't charge devices It happens sometimes but not always. I already restarted it once. power related.
- domain: power
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_049
- symptom: screen has dead pixels It happens sometimes but not always. I already restarted it once. display related.
- domain: tv
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_050
- symptom: sound cuts out intermittently It happens sometimes but not always. I already restarted it once. audio related.
- domain: audio
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_051
- symptom: my wifi is not working It happens sometimes but not always. I already restarted it once. wifi related.
- domain: wifi
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_052
- symptom: phone won't charge when plugged in It happens sometimes but not always. I already restarted it once. phone related.
- domain: phone
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_053
- symptom: tv red standby light blinks 6 times It happens sometimes but not always. I already restarted it once. tv related.
- domain: tv
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_054
- symptom: laptop keyboard not typing It happens sometimes but not always. I already restarted it once. laptop related.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_055
- symptom: smart doorbell not ringing phone It happens sometimes but not always. I already restarted it once. iot related.
- domain: iot
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_056
- symptom: vpn connection keeps dropping It happens sometimes but not always. I already restarted it once. networking related.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_057
- symptom: external hard drive not showing up It happens sometimes but not always. I already restarted it once. peripheral related.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_058
- symptom: power bank won't charge devices It happens sometimes but not always. I already restarted it once. power related.
- domain: power
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_059
- symptom: screen has dead pixels It happens sometimes but not always. I already restarted it once. display related.
- domain: tv
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_060
- symptom: sound cuts out intermittently It happens sometimes but not always. I already restarted it once. audio related.
- domain: audio
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_061
- symptom: my wifi is not working No error message. Other devices on the same network work fine. I checked cables already. wifi symptom.
- domain: wifi
- severity: critical
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_062
- symptom: phone won't charge when plugged in No error message. Other devices on the same network work fine. I checked cables already. phone symptom.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_063
- symptom: tv red standby light blinks 6 times No error message. Other devices on the same network work fine. I checked cables already. tv symptom.
- domain: tv
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_064
- symptom: laptop keyboard not typing No error message. Other devices on the same network work fine. I checked cables already. laptop symptom.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_065
- symptom: smart doorbell not ringing phone No error message. Other devices on the same network work fine. I checked cables already. iot symptom.
- domain: iot
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_066
- symptom: vpn connection keeps dropping No error message. Other devices on the same network work fine. I checked cables already. networking symptom.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_067
- symptom: external hard drive not showing up No error message. Other devices on the same network work fine. I checked cables already. peripheral symptom.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_068
- symptom: power bank won't charge devices No error message. Other devices on the same network work fine. I checked cables already. power symptom.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 16

# sim_level_069
- symptom: screen has dead pixels No error message. Other devices on the same network work fine. I checked cables already. display symptom.
- domain: tv
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_070
- symptom: sound cuts out intermittently No error message. Other devices on the same network work fine. I checked cables already. audio symptom.
- domain: audio
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_071
- symptom: my wifi is not working No error message. Other devices on the same network work fine. I checked cables already. wifi symptom.
- domain: wifi
- severity: critical
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_072
- symptom: phone won't charge when plugged in No error message. Other devices on the same network work fine. I checked cables already. phone symptom.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_073
- symptom: tv red standby light blinks 6 times No error message. Other devices on the same network work fine. I checked cables already. tv symptom.
- domain: tv
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_074
- symptom: laptop keyboard not typing No error message. Other devices on the same network work fine. I checked cables already. laptop symptom.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_075
- symptom: smart doorbell not ringing phone No error message. Other devices on the same network work fine. I checked cables already. iot symptom.
- domain: iot
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_076
- symptom: vpn connection keeps dropping No error message. Other devices on the same network work fine. I checked cables already. networking symptom.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_077
- symptom: external hard drive not showing up No error message. Other devices on the same network work fine. I checked cables already. peripheral symptom.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_078
- symptom: power bank won't charge devices No error message. Other devices on the same network work fine. I checked cables already. power symptom.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_079
- symptom: screen has dead pixels No error message. Other devices on the same network work fine. I checked cables already. display symptom.
- domain: tv
- severity: critical
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_080
- symptom: sound cuts out intermittently No error message. Other devices on the same network work fine. I checked cables already. audio symptom.
- domain: audio
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_081
- symptom: my wifi is not working Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex wifi issue.
- domain: wifi
- severity: critical
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_082
- symptom: phone won't charge when plugged in Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex phone issue.
- domain: phone
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_083
- symptom: tv red standby light blinks 6 times Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex tv issue.
- domain: tv
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_084
- symptom: laptop keyboard not typing Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex laptop issue.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_085
- symptom: smart doorbell not ringing phone Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex iot issue.
- domain: iot
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_086
- symptom: vpn connection keeps dropping Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex networking issue.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_087
- symptom: external hard drive not showing up Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex peripheral issue.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_088
- symptom: power bank won't charge devices Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex power issue.
- domain: power
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 15

# sim_level_089
- symptom: screen has dead pixels Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex display issue.
- domain: tv
- severity: critical
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_090
- symptom: sound cuts out intermittently Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex audio issue.
- domain: audio
- severity: medium
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_091
- symptom: my wifi is not working Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex wifi issue.
- domain: wifi
- severity: critical
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_092
- symptom: phone won't charge when plugged in Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex phone issue.
- domain: phone
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_093
- symptom: tv red standby light blinks 6 times Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex tv issue.
- domain: tv
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_094
- symptom: laptop keyboard not typing Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex laptop issue.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_095
- symptom: smart doorbell not ringing phone Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex iot issue.
- domain: iot
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_096
- symptom: vpn connection keeps dropping Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex networking issue.
- domain: wifi
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_097
- symptom: external hard drive not showing up Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex peripheral issue.
- domain: laptop
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_098
- symptom: power bank won't charge devices Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex power issue.
- domain: power
- severity: medium
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_099
- symptom: screen has dead pixels Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex display issue.
- domain: tv
- severity: critical
- verdict: resolved
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0

# sim_level_100
- symptom: sound cuts out intermittently Intermittent, only at night. Multiple symptoms at once. I tried resetting and it didn't help. Complex audio issue.
- domain: audio
- severity: medium
- verdict: clarification_needed
- fallbacks: ['F-04']
- skills_used: ['T6', 'T3', 'T4', 'T5']
- sources_cited: []
- traceability_rate: 1.0
- turn_duration_ms: 0
