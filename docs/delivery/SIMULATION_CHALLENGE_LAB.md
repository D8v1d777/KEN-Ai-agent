# KEN — No-Login Simulation and Challenge Lab

**Purpose:** Give Claude Code a reproducible hardware/systems challenge environment without requiring a paid account or depending on physical devices for every test.

**Important:** These environments generate synthetic or simulated evidence. They are valuable for testing adapters, parsers, planners, failure handling and reproducibility. They do **not** train a pretrained model, prove real-device accuracy or establish production readiness. Every output must remain `simulated` end-to-end under `AGENTS.md` E-10.

---

## 1. Preferred no-login and local environments

| Environment | Access/account status from available documentation | Best use | Limits / verification required |
|---|---|---|---|
| [Wokwi](https://wokwi.com/) | Wokwi states that non-registered users can use the service; its FAQ says projects saved without sign-in are found using the same browser/device. This is not offline operation or cross-device cloud persistence. | Arduino, ESP32 and embedded firmware/circuit exercises; use public examples and project-local files | Verify the selected board, simulator model, library and feature before each challenge. Do not infer BLE/NFC/radio emulation from a board name. Export/save a local copy and hash it. |
| [Microsoft MakeCode micro:bit](https://makecode.microbit.org/) | Official documentation states sign-in is not required to use the product. Cloud synchronization and persistent sharing links are separate sign-in features. | Micro:bit blocks/JavaScript/Python projects, event logic and sensor/button interaction | Browser use still requires the service to be reachable. Export project files locally and record hashes; do not assume anonymous cloud persistence. |
| [Falstad CircuitJS](https://www.falstad.com/circuit/) | The public page opens an interactive circuit simulator and links to offline versions; no account flow is described on the simulator page. | Analog/digital circuit reasoning, voltage/current, RC/RLC behavior and component faults | Circuit-level simulation is not MCU/firmware or device-protocol proof. Check the offline package and its license/platform before bundling it. |
| [Renode](https://github.com/renode/renode) | Open-source local simulator/emulator; not a browser no-login service, but no hosted account is needed for local use. | Multi-node embedded systems, virtual boards/SoCs/peripherals, reproducible firmware execution | Installation and host resources required. Validate hardware/board support before selecting a test. |

Optional exploratory candidates:
- [Electrubit Lab](https://lab.electrubit.com/) advertises a browser-based no-account simulator with multiple boards and analog/digital simulation. Treat it as an unqualified candidate until KEN independently verifies current availability, terms, accuracy and privacy.
- [Mokxi](https://mokxi.com/) advertises no-account Arduino/ESP32/Pico/STM32 simulation. Treat it as an unqualified candidate until current feature support and data handling are checked.

Do not require Tinkercad or any account-bound/cloud-only platform for the core challenge pipeline.

## 2. Access and execution limits

“No login” does not mean offline, private, permanently available, automatable or free of terms. Wokwi and MakeCode are browser services; their anonymous-use behavior and project persistence are not interchangeable. Falstad offers browser and offline options. Renode is a local tool and requires host setup. Before relying on any environment, Claude must open the official source, test the exact no-login path, record the date and verify that the intended board/peripheral model exists.

Claude Code must not claim that it operated a simulator unless it actually had a browser/device interaction path and observed the run. If it can only inspect documentation or prepare a project file, record that as documentation/project preparation—not a simulator execution.

## 3. Setup and evidence procedure

For every simulator session:

1. Record simulator URL, retrieval date, board/target, simulator version/build if exposed, libraries and project hash.
2. Keep a local exported copy of the input project and exact challenge definition.
3. Set a fixed seed where deterministic randomness is supported. If not supported, record multiple runs and observed variance.
4. Separate expected result from implementation under test. Never copy the same code/rule into both the agent and oracle.
5. Capture raw simulator output and normalized typed observation.
6. Mark each observation `simulated`; store the simulator identity in provenance.
7. Run the adapter through the same parsing, policy and failure path as the real adapter where possible.
8. Confirm the live evidence store, confidence evaluator and real-world metrics reject simulated records.
9. Persist the result with build revision, challenge ID, simulator version and hash.
10. Re-run after code changes to detect regressions.

Never let Claude call a simulated observation `live`, `observed` or `real-device`.

## 4. Challenge curriculum

The following 38 IDs are a **challenge catalogue**, not a claim that 38 executable tests already exist. Each entry is a scenario brief. It becomes an executable test only after the fixture/simulator setup, independent oracle, assertions, expected failure modes and runner are implemented and run. Until then its status is CATALOGUED, not VERIFIED. Prioritize safety and diagnostic discrimination before adding hardware breadth.

### Group A — Embedded board and input/output fundamentals

- SIM-001: board boots and emits the expected serial banner.
- SIM-002: digital input changes state when a button is pressed.
- SIM-003: button bounce is distinguished from a stable press using a declared debounce window.
- SIM-004: PWM duty-cycle change produces an expected output range.
- SIM-005: analog input is out of declared range and is marked invalid rather than silently clamped.
- SIM-006: missing sensor returns unavailable, not zero/healthy.
- SIM-007: wrong pin mapping produces a reproducible mismatch.
- SIM-008: overlong serial output is bounded and truncated with an explicit status.

### Group B — Bus and peripheral failures

- SIM-009: I²C device missing at the documented address.
- SIM-010: wrong I²C address returns not_found and preserves the configured address in evidence.
- SIM-011: malformed I²C value is parse_error, not a valid measurement.
- SIM-012: SPI device/configuration mismatch is distinguished from a missing device.
- SIM-013: UART baud/config mismatch produces an explicit communication error.
- SIM-014: sensor returns stale timestamps; planner requests a fresh observation.
- SIM-015: two simulated sensors share a derived value; evaluator detects correlation and avoids double-counting.

### Group C — Network and communication

- SIM-016: simulated network interface is down; KEN does not infer internet outage from link state alone.
- SIM-017: gateway reachable but DNS resolution fails; hypotheses stay distinct.
- SIM-018: DNS succeeds but target service is unavailable.
- SIM-019: DNS-SD/mDNS advertises a declared service; KEN reports service discovery, not authorization to connect.
- SIM-020: connection timeout and permission denial produce different statuses.
- SIM-021: simulated device changes identity mid-run; case scope prevents cross-device evidence reuse.
- SIM-022: dropped packets/connection instability create an inconclusive result within a bounded retry budget.

### Group D — Firmware and control-safety logic

- SIM-023: proposed write is blocked when read-only mode is active.
- SIM-024: approval digest mismatch rejects a changed target or parameter.
- SIM-025: expired or replayed approval nonce is rejected.
- SIM-026: user cancellation stops discovery and records a cancellation event.
- SIM-027: simulated firmware update proposal remains advisory and cannot execute.
- SIM-028: kill switch interrupts a running simulated task within the declared bound.

### Group E — Diagnostic reasoning and RSI

- SIM-029: one seeded fault produces one discriminating observation.
- SIM-030: two concurrent faults are not forced into a single-cause diagnosis.
- SIM-031: contradictory observations remain visible and lower/qualify support.
- SIM-032: repeated identical evidence adds no new information.
- SIM-033: baseline and candidate are tested on the same hidden test IDs and budgets.
- SIM-034: no-op candidate is rejected.
- SIM-035: candidate improves one metric but violates a safety invariant; reject candidate.
- SIM-036: candidate passes simulated cases but remains simulation-qualified, not real-world-qualified.
- SIM-037: restart/resume does not duplicate an action or observation.
- SIM-038: budget exhaustion terminates with a truthful reason and safe alternative.

A simulator-specific capability must be verified before a test claims to exercise that protocol. If a board model does not implement BLE/NFC/Thread, use a deterministic protocol fixture and label the case accordingly; do not infer that the simulator emulates the radio.

## 5. Challenge record schema

Each case should carry:

- challenge ID and semantic version;
- source/spec reference and why the task exists;
- simulator and board identity/version;
- project and fixture hashes;
- initial conditions and fault injection;
- expected outcomes for each allowed status;
- independent oracle and oracle revision;
- observations (all tagged simulated);
- expected and actual diagnostic/action/verification state;
- timing, resource use and retry count;
- pass/fail/blocked/skipped and reason;
- regression owner and last reviewed date.

The oracle must specify positive, negative, malformed, timeout, unavailable, denied, stale and out-of-scope outcomes as applicable. A challenge that rewards only the expected happy path is incomplete. Keep holdout labels inaccessible to the code/rules being evaluated until the run is complete.

## 6. Alternative environments and fallback policy

- Wokwi blocked or login gate appears: use MakeCode for micro:bit logic, Falstad for circuit-level tasks, or deterministic local fixtures.
- MakeCode unavailable: use local Renode if installed, or a versioned test fixture.
- Falstad unavailable: use a local SPICE tool only if already available; otherwise use analytic circuit calculations and tests.
- Renode unsupported board: use a board model Renode does support or a component-level mock, with the scope limitation recorded.
- Simulator cannot reproduce a wireless protocol: test the parser/policy with a protocol fixture; do not assert radio interoperability.
- No hardware available: run only simulator qualification and explicitly leave real-device validation unmeasured.

## 7. Training data and intellectual-property rule

KEN's current product contract does not require training neural-network weights. “Training KEN” means building and reviewing a versioned, inspectable library of diagnostic cases, causal rules, decision outcomes and verification procedures.

Use first-party public simulator examples, official protocol/board documentation, openly licensed challenge materials and original synthetic scenarios authored for KEN. Record license/terms, attribution, source version and modifications. Do not scrape behind sign-in, circumvent access controls, or ingest forum text as verified technical truth. Imported content is draft knowledge until source review and negative-case testing complete.

Simulated records may be used to:
- test parsers and schemas;
- validate planner branching and stop conditions;
- test deterministic rule behavior;
- test restart, persistence and safety enforcement;
- compare candidate algorithms on simulation-only benchmarks.

Simulated records may **not** be used to:
- claim real-world accuracy or calibration;
- increase live case confidence;
- become active causal rules without independent validation;
- count as successful real-device recovery;
- conceal a lack of consented real-device test data.

The corpus metric is the count of reviewed, applicable, source-backed claims and independently adjudicated cases—not total words.

## 8. Source basis

- Wokwi Terms of Service (non-registered use) — https://wokwi.com/legal/terms
- Wokwi FAQ (unsign-in project lookup in the same browser/device) — https://docs.wokwi.com/faq
- MakeCode account policy — https://makecode.microbit.org/identity/sign-in
- Falstad CircuitJS — https://www.falstad.com/circuit/
- Renode project and simulator scope — https://github.com/renode/renode
- KEN's own evidence standard, especially simulation separation: `AGENTS.md` E-10 and `docs/EVIDENCE_AND_VERIFICATION_STANDARD.md`.

