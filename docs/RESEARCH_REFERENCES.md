# KEN — Engineering Research References

This page records external engineering references used to ground the proposed architecture. These references support engineering methods and platform interfaces; they do not establish that KEN has implemented them or that any specific KB record is factually correct.

## 1. Risk management, evaluation and agent security

### NIST AI Risk Management Framework 1.0
https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf

Relevant guidance: the MEASURE function describes quantitative, qualitative or mixed-method assessment, benchmarking and monitoring of risk and impacts. It calls for rigorous testing, performance assessment, uncertainty measures, comparison with benchmarks and formal reporting. Apply this mindset to KEN's diagnostic accuracy, abstention, false positives, source coverage and resource measurements.

### OWASP AI Agent Security Cheat Sheet
https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html

Relevant guidance: least privilege, structured output validation, human approval for high-risk operations, session isolation, monitoring, separation of decision and execution, sandboxing, and adversarial testing. These controls are useful even though KEN is not an LLM wrapper.

### OWASP Top 10 for Agentic Applications 2026 — Tool Misuse and Exploitation
https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/

Relevant guidance: define per-tool scopes and least privilege, limit rates and egress, require action-level authorization for high-impact operations, and independently validate tool calls. KEN should enforce this in the execution/policy layer rather than relying on prompts.

## 2. Windows diagnostic interfaces

### Get-NetIPConfiguration — Microsoft Learn
https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netipconfiguration

Documented capability: retrieves usable network interfaces, IP addresses and DNS server configuration. Suitable as a read-only input to a Windows network adapter, subject to version and permission checks.

### Test-NetConnection — Microsoft Learn
https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection

Documented capability: connection diagnostics including ICMP, TCP port tests, route tracing and route-selection diagnostics. An adapter must preserve the distinction between test execution and what a specific result means.

### Packet Monitor (Pktmon) — Microsoft Learn
https://learn.microsoft.com/en-us/windows-server/networking/technologies/pktmon/pktmon

Documented capability: in-box Windows cross-component packet capture, packet-drop detection, filtering and counters. Capture can include sensitive network metadata and must require explicit, scoped user consent; it is not a default background probe.

### Powercfg command-line options — Microsoft Learn
https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options

Documented capabilities include battery reports, SleepStudy, energy reports and related diagnostics. Availability and useful interpretation vary by hardware and Windows power model.

### Modern Standby SleepStudy — Microsoft Learn
https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/modern-standby-sleepstudy

Provides guidance on producing and interpreting SleepStudy reports. It is relevant when battery drain occurs during Modern Standby; it does not apply to every PC or every sleep implementation.

## 3. Linux and network diagnostics

### NetworkManager nmcli reference manual
https://networkmanager.pages.freedesktop.org/NetworkManager/NetworkManager/nmcli.html

Documented capability: inspect NetworkManager device and connection state. Prefer read-only status/show operations; do not treat nmcli's state-management commands as harmless probes.

### Ubuntu Core — Explore network status
https://documentation.ubuntu.com/core/explanation/system-snaps/network-manager/how-to-guides/explore-network-status/

Examples of using nmcli to inspect device, connection and radio state. Applicability depends on whether NetworkManager is installed and manages the target interface.

### Linux kernel — System Sleep States
https://docs.kernel.org/admin-guide/pm/sleep-states.html

Describes Linux system sleep states and the sysfs interface. Writing to these interfaces changes system state; KEN must not treat them as read-only observation endpoints.

## 4. Durable storage

### SQLite Atomic Commit
https://www.sqlite.org/atomiccommit.html

Explains SQLite's atomic commit behavior and why transactions matter when a process or system fails during updates. KEN should use transactions so a case/action/verification update is not partially persisted.

### SQLite Write-Ahead Logging
https://www.sqlite.org/wal.html

Describes WAL benefits and trade-offs. Notably, all processes using a WAL database must be on the same host; WAL is not suitable for a network filesystem. Choose journal mode based on actual deployment.

### SQLite Transactions
https://www.sqlite.org/lang_transaction.html

Defines transaction behavior and explicit BEGIN/COMMIT/ROLLBACK semantics. Use these to protect multi-record lifecycle transitions.

## 5. How to use these references responsibly

- Check the current source before implementing against it; URLs and platform behavior can change.
- Record exact version, retrieval date and applicability in the source registry for each implemented rule.
- A framework/security reference supports an engineering control; it is not a factual source for a TV error code, battery threshold or repair procedure.
- Use exact manufacturer service/support documentation for model-specific hardware procedures.
- Use OS/vendor documentation for command behavior, permissions and supported versions.
- Use independent technical references for protocol/standard behavior.
- Do not create synthetic URLs, generic source IDs or fake citations to inflate traceability.
- Keep simulated challenge data out of production evidence and accuracy metrics.


## 6. Protocol specifications for networking knowledge

### RFC 1034 — Domain Names: Concepts and Facilities
https://www.rfc-editor.org/rfc/rfc1034.html

Defines core DNS concepts, the hierarchical namespace, resource records, resolvers and name-server behavior. Read with RFC 1035 and later updates; do not treat the 1987 text alone as a complete statement of current DNS security or operational practice.

### RFC 1035 — Domain Names: Implementation and Specification
https://www.rfc-editor.org/rfc/rfc1035.html

Documents DNS message formats and protocol operation. Use the RFC Editor status page and update history to identify later changes before encoding behavior in a diagnostic rule.

### RFC 2131 — Dynamic Host Configuration Protocol
https://www.rfc-editor.org/rfc/rfc2131.html

Defines DHCP behavior and client/server address/configuration exchange. It is useful for understanding address allocation and lease-related fault models. It is not a vendor guide for a particular router's DHCP interface.

## 7. Security testing methodology

### NIST SP 800-115 — Technical Guide to Information Security Testing and Assessment
https://csrc.nist.gov/pubs/sp/800/115/final

A methodology reference for planning, conducting, analyzing and reporting technical security tests. It is an older publication (2008); use it for foundational testing structure, not as a current control catalogue or authorization to scan. Verify applicable current laws, organizational policy and system-owner permission before any security test.

### OWASP Top 10 for Agentic Applications 2026 — ASI02: Tool Misuse and Exploitation
https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/

Discusses legitimate-tool misuse, over-scoped capabilities, unvalidated input forwarding, unsafe browsing/tool chaining and resource-loop abuse. KEN does not rely on an LLM, so this is not a claim of direct architectural equivalence or a compliance standard; the least-privilege, tool-scope and authorization principles remain relevant to any software agent that can invoke tools.

## 8. Source applicability and maintenance

**Reference links checked:** 25 December 2026. Re-check every source at implementation time because platform support, APIs and recommendations can change.

- The NIST AI RMF provides a risk-measurement framework; it does not validate KEN's technical diagnoses.
- OWASP agentic guidance informs tool-security design; it does not replace conventional secure software engineering or a formal threat model.
- Microsoft cmdlet documentation establishes command semantics and supported parameters; it does not establish that a command result means a specific fault is fixed.
- Linux and NetworkManager documentation applies only when the target is actually managed by the documented subsystem.
- SQLite documentation informs transaction and journal choices; the chosen mode must be tested on the actual filesystem and process model.
- IETF RFCs describe protocols but can be updated or supplemented. Check status, errata and updates before creating rules.
- Manufacturer repair/service documentation takes precedence for model-specific hardware procedures.
- A research reference in this file is not automatically a reviewed KEN source-registry entry. Each diagnostic rule still needs its own claim-level source review, applicability and version record.
- Do not interpret NIST SP 800-115 as permission to scan systems. Authorization and scope must be established separately.
