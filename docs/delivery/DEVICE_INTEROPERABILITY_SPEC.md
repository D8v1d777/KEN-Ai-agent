# KEN — Wireless and Device Interoperability Specification

**Status:** Proposed architecture and staged implementation contract.  
**Security stance:** Explicitly authorized devices, least privilege, read-only by default, visible consent and auditable actions.

## 1. Product truth: “any wireless device” is not a technically valid compatibility promise

Wi-Fi, Bluetooth, NFC, Thread, Zigbee, Matter, infrared and proprietary RF are not one interchangeable protocol. Radios, application protocols, pairing models, operating-system permissions, device firmware, vendor APIs and exposed data differ. A device may have a radio but expose no diagnostic interface. Some capabilities require a gateway, controller, coordinator, transceiver or vendor credential. Others are intentionally inaccessible.

KEN must therefore implement a **capability-based adapter architecture**, publish a per-device support matrix and return \`unsupported\` when an actual interface is absent. Do not promise discovery or inspection of every nearby device. This is consistent with NIST's device identification, data protection, logical interface access and authorized configuration capabilities.

## 2. Scope and authorization

Each session begins with a user-selected target or an explicitly scoped local environment. Default scope is the local host and, where relevant, the configured gateway. Any additional target requires the user to identify it and attest that they own or are authorized to diagnose it. Scope expires with the case/session unless renewed.

Prohibited: scanning public or unrelated networks; passive collection of unrelated device data; credential guessing; bypassing pairing or authentication; spoofing devices; stealth access; extracting private keys; packet interception for third-party traffic; changing configuration without exact approval; automatic firmware updates; factory resets; lock/alarm bypass; or exploiting device vulnerabilities.

The goal is interoperable diagnostics, not covert surveillance or remote access without permission.

## 3. Adapter capability manifest

Every adapter must publish a versioned manifest:

- \`adapter_id\`, version, vendor/protocol and protocol version.
- Supported OS, runtime, hardware/radio and device families.
- Discovery method and exact target-scope rules.
- Required OS permissions, user consent and pairing state.
- Required credentials or device-side enrollment, described without storing secrets in logs.
- Allowed capabilities: metadata, status read, diagnostic read, bounded control.
- Explicitly denied capabilities: arbitrary commands, firmware writes, credential operations, destructive changes.
- Input/output schema, maximum size and parser version.
- Timeouts, retry limit, rate limit and resource ceiling.
- Data fields collected, redaction and retention.
- Trust model, encryption/authentication expectations and security references.
- Failure statuses: unsupported, permission_required, denied, not_found, timeout, stale, parse_error, authentication_required, simulated.
- Independent verifier and rollback/stop behavior for any permitted write.

A capability is available only when both the manifest and runtime checks say it is supported. A generic adapter that accepts arbitrary strings or shell commands is not allowed.

## 4. Protocol-specific roadmap

### 4.1 Wi-Fi / IP local network

Wi-Fi is a link/network access technology, not a universal device-inspection API. KEN may inspect its own network interface and use an authorized router/gateway/vendor API when configured. For local service discovery, DNS-SD and mDNS can identify services that explicitly advertise themselves on the local link; they do not grant access to the service or reveal all capabilities.

**First release:**
- Read local interface state, route/default gateway and resolver status through platform-specific APIs.
- Discover only documented service types within the approved local link and a user-initiated session.
- Do not perform arbitrary port sweeps or infer “healthy” because a host responds.
- Use configured router exports/vendor APIs where documented and authenticated.

**Fallback:** ask the user to export a redacted router client/status report or perform a guided check in the router's official app. Mark missing API telemetry unavailable, not healthy.

### 4.2 Bluetooth Classic / Bluetooth Low Energy

Bluetooth security is built from pairing, bonding, device authentication, encryption and message integrity. BLE GATT is a structured service/characteristic interface; not every device exposes useful or readable characteristics.

**First release target:** user-triggered discovery of a selected device and read-only access to explicitly documented, readable GATT characteristics after the required permission/pairing/authentication. Do not attempt to bypass pairing or enumerate/write unknown characteristics.

On Android 12+, the relevant platform permissions include \`BLUETOOTH_SCAN\`, \`BLUETOOTH_ADVERTISE\` when advertising is needed and \`BLUETOOTH_CONNECT\` when connecting to paired devices. Use the Android Companion Device Manager where appropriate. Ask for permission only when the selected feature needs it.

**Fallback:** Android/Windows Bluetooth settings, vendor app diagnostics or a user-exported sanitized device report. If the device does not expose a supported service, say so plainly.

### 4.3 NFC

NFC commonly exchanges short-range application data. NFC Forum NDEF provides a standard message/record format for NFC Forum tags and compliant devices; it does not imply that arbitrary hardware internals are readable.

**First release target:** explicit user tap and read-only NDEF parsing. Treat every URI/text/payload as untrusted data. Never auto-open URLs, execute instructions, pair, join Wi-Fi, write tags or change state solely because a tag was read. A later write capability would need an exact-action approval and a device-specific test.

**Fallback:** display the decoded text for the user to copy, or ask for a manually supplied identifier. If the device is not an NDEF tag and has no supported application protocol, mark unsupported.

### 4.4 Matter

Matter is an IP-based application-layer smart-home standard using existing networking technologies including BLE for setup and Wi-Fi, Thread or Ethernet for connectivity. Commissioning and access are governed by a fabric/security model. A generic Wi-Fi or BLE scanner is not a substitute for a Matter controller.

**Later-stage target:** integrate a maintained Matter controller/SDK, operate only on devices commissioned to a fabric the user administers, expose typed read-only clusters first and require explicit consent for supported control actions. Pin protocol/SDK versions and test multi-admin, fabric membership, offline and permission-denied cases.

**Fallback:** use the user's existing Matter controller/hub or manufacturer app to export device status. Do not attempt commissioning without the owner.

### 4.5 Thread, Zigbee, proprietary RF and infrared

These may require a compatible radio, coordinator, border router, hub, region-appropriate hardware or vendor protocol. They are not available just because the laptop or phone has Wi-Fi/Bluetooth.

**Later-stage target:** adapter per radio/coordinator and profile, with protocol conformance, hardware identity, pairing/authorization, encrypted transport where applicable and safe read-only exposure. For IR/RF, the physical transceiver and local regulatory limits must be explicit.

**Fallback:** gateway export or vendor app; otherwise mark unsupported. Do not synthesize direct device access.

## 5. Access levels

| Level | Allowed behavior | Release policy |
|---|---|---|
| L0 — Identify | User-selected device metadata and supported capability list | Earliest |
| L1 — Read | Documented status/diagnostic reads, read-only and authenticated | First public target per adapter |
| L2 — Controlled operation | Narrow, reversible settings with exact action approval, expiry, audit and verifier | Later; per-action qualification |
| L3 — High impact | Firmware flashing, factory reset, credentials, locks, alarms, destructive storage/network changes | Not autonomously supported; remain out of scope |

A successful connection is not permission to read everything. A readable characteristic is not permission to write it.

## 6. Device identity and privacy

Store only fields needed for the active case. Redact MAC addresses, serials, SSIDs, IPs, account identifiers and advertising payloads unless a specific troubleshooting question requires them and the user consents. Never retain full packet captures by default. No diagnostics leave the device without explicit disclosure and consent.

Use stable internal case-scoped identifiers rather than globally profiling nearby devices. Provide a visible “stop discovery” control, a bounded discovery window and a record of what was queried.

## 7. Failure and alternative protocol

Each adapter must implement a typed failure map:

- Missing radio/driver → \`unsupported\`; offer vendor OS settings or a guided user observation.
- Permission denied → \`permission_required\`; offer a single explanation and allow cancellation.
- Pairing/authentication failure → \`authentication_required\`; use owner-controlled pairing UI or vendor documentation.
- No public API/service → \`no_supported_interface\`; ask for a sanitized official export.
- Device offline → \`unavailable\`; suggest a safe power/network status check, not repeated active probes.
- Unknown protocol/model → \`unknown_device\`; collect only user-provided model details and stop device interrogation.
- SDK/simulator unavailable → deterministic fixture path, tagged \`simulated\`.
- Unexpected write/side effect → stop, persist event and invoke the documented rollback/incident path where safe.

No fallback may bypass user authorization, device authentication or platform permission controls.

## 8. Test matrix

For each adapter test:
- supported protocol/version and known unsupported versions;
- positive and negative permission paths;
- unauthenticated and authenticated connection;
- denied/invalid pairing;
- malformed advertisement/packet/record;
- parser bounds, oversized fields and timeout;
- repeated device IDs and privacy redaction;
- local target scope enforcement;
- replayed command/approval rejection;
- no write from read-only mode;
- user cancellation and kill switch;
- simulated device path labelled T;
- authorized real-device smoke test with independent expected state, if hardware is available.

**Release statement:** KEN supports only the rows in its tested compatibility matrix. No generic “all Wi-Fi/Bluetooth/NFC devices” wording is permitted.
