# Ken — Training Sources (Complete Source Registry)

Ken is an AI agent built from scratch and trained on real data. This file lists **every important source required to train Ken**, organized by data category. There is no artificial limit — every critical and high-relevance source for training is included here.

## Core principle: the internet is Ken's source of truth

Ken's training data, diagnostic facts, error codes, blink codes, fix procedures, and architectural decisions come from **real internet sources** — never invented scenarios or synthetic guesses. Every fact Ken uses must be traceable to at least one source ID below.

## Authorized research channels (how to gather sources)

| Channel | Tool / Method | What it provides |
|---------|---------------|------------------|
| AgentReach for Claude Code | YouTube video transcripts | How to build AI agents from scratch, low-resource LLM training, on-device inference, agent architectures, RAG, technical troubleshooting systems |
| AgentReach for Claude Code | Reddit posts/comments | Real user problems, repair advice, deployment experiences (r/LocalLLaMA, r/MachineLearning, r/techsupport, r/hardware, r/android, r/windows, r/linux, r/IoT, r/VoiceAI, r/LanguageTechnology) |
| Direct browsing / search | Technical blogs, GitHub, open-source repos | llama.cpp, Piper TTS, Vosk STT, Whisper.cpp, small language model training guides, agent frameworks |
| Direct browsing / search | Vendor documentation | Manufacturer support pages, error-code databases, service manuals, firmware release notes |

**Rule (C-11):** Every training fact must cite a source ID from this file. `traceability_rate` ≥ 98%. Zero unsourced facts permitted.

Source ID format: `<category>-<org>-<slug>` (e.g., `ERRATA-IEEE-802-11`). Sources marked `REQUIRED` are mandatory for launch; `OPTIONAL` enhance coverage.

---

## 1. Standards & specifications (error codes, protocols, technical specs)

| Source ID | Organization | What it provides | Relevance | Status |
|-----------|--------------|------------------|-----------|--------|
| STD-IEEE-802-11 | IEEE | Wi-Fi standards, frames, auth/assoc codes, reason codes | Wi-Fi diagnostics | REQUIRED |
| STD-IEEE-802-3 | IEEE | Ethernet standards, link codes | Network diagnostics | REQUIRED |
| STD-IETF-RFC | IETF | TCP/IP, HTTP, DHCP, DNS, ARP, ICMP specs and codes | Network troubleshooting | REQUIRED |
| STD-USB-IF | USB Implementers Forum | USB specs, power delivery, device classes | Peripheral/charging diagnostics | REQUIRED |
| STD-HDMI-ORG | HDMI Forum | HDMI specs, EDID, error/handshake behavior | TV/display diagnostics | REQUIRED |
| STD-DISPLAY | VESA | DisplayPort, DisplayID, EDID | Monitor/laptop display diagnostics | REQUIRED |
| STD-BLUETOOTH-SIG | Bluetooth SIG | Bluetooth specs, GATT, pairing/error codes | IoT/peripheral diagnostics | REQUIRED |
| STD-ZIGBEE | Connectivity Standards Alliance | Zigbee specs, device profiles | IoT diagnostics | REQUIRED |
| STD-MATTER | CSA | Matter smart-home spec | IoT diagnostics | REQUIRED |
| STD-ACPI | UEFI Forum | ACPI specs, power states, sleep/wake | Laptop power diagnostics | REQUIRED |
| STD-SMART | T13/INCITS | S.M.A.R.T. disk attributes, thresholds | Storage/disk health diagnostics | REQUIRED |

## 2. Vendor & manufacturer documentation (error codes, blink codes, manuals)

| Source ID | Organization | What it provides | Relevance | Status |
|-----------|--------------|------------------|-----------|--------|
| VEND-APPLE-SUPPORT | Apple | iPhone/Mac error codes, LED blink codes, support articles | Phone/laptop diagnostics | REQUIRED |
| VEND-SAMSUNG-SUPPORT | Samsung | Galaxy phone/TV error codes, service manuals | Phone/TV diagnostics | REQUIRED |
| VEND-LG-SUPPORT | LG | TV/monitor error codes, blink codes | TV diagnostics | REQUIRED |
| VEND-SONY-SUPPORT | Sony | TV error codes, blink codes, support articles | TV diagnostics | REQUIRED |
| VEND-DELL-SUPPORT | Dell | Laptop error codes, beep codes, diagnostics LEDs | Laptop diagnostics | REQUIRED |
| VEND-HP-SUPPORT | HP | Laptop/printer error codes, blink codes | Laptop/printer diagnostics | REQUIRED |
| VEND-LENOVO-SUPPORT | Lenovo | Laptop error codes, beep codes | Laptop diagnostics | REQUIRED |
| VEND-ASUS-SUPPORT | ASUS | Laptop/motherboard error codes, beep codes | Laptop/hardware diagnostics | REQUIRED |
| VEND-ACER-SUPPORT | Acer | Laptop error codes, blink codes | Laptop diagnostics | REQUIRED |
| VEND-MICROSOFT-SUPPORT | Microsoft | Windows error codes, BSOD codes, troubleshooting guides | Laptop/OS diagnostics | REQUIRED |
| VEND-GOOGLE-SUPPORT | Google | Android error codes, Pixel/Nest troubleshooting | Phone/IoT diagnostics | REQUIRED |
| VEND-CISCO-SUPPORT | Cisco | Router/switch error codes, LED patterns | Network diagnostics | REQUIRED |
| VEND-NETGEAR-SUPPORT | Netgear | Router error codes, LED patterns | Wi-Fi/router diagnostics | REQUIRED |
| VEND-TPLINK-SUPPORT | TP-Link | Router error codes, LED patterns | Wi-Fi/router diagnostics | REQUIRED |
| VEND-ASUS-NETWORKING | ASUS | Router error codes, LED patterns | Wi-Fi/router diagnostics | REQUIRED |
| VEND-UBQUITI | Ubiquiti | UniFi/EdgeMax error codes, logs | Network diagnostics | REQUIRED |
| VEND-ARRIS | ARRIS | Modem/router error codes, signal levels | ISP/router diagnostics | REQUIRED |
| VEND-MOTOROLA | Motorola | Modem/router error codes, signal levels | ISP/router diagnostics | REQUIRED |
| VEND-HP-PRINTER | HP | Printer error codes, blink codes | Peripheral diagnostics | REQUIRED |
| VEND-EPSON-PRINTER | Epson | Printer error codes, blink codes | Peripheral diagnostics | REQUIRED |
| VEND-CANON-PRINTER | Canon | Printer error codes, blink codes | Peripheral diagnostics | REQUIRED |

## 3. Repair communities & real fix histories (anonymized real-world resolutions)

| Source ID | Organization | What it provides | Relevance | Status |
|-----------|--------------|------------------|-----------|--------|
| REPAIR-IFIXIT | iFixit | Repair guides, teardowns, troubleshooting, error codes | All device domains | REQUIRED |
| REPAIR-RED-ELEPHANT | Red Elephant | Repair data (structured) | All device domains | REQUIRED |
| FORUM-XDA-DEVELOPERS | XDA | Android phone troubleshooting, firmware, boot issues | Phone diagnostics | REQUIRED |
| FORUM-MACRUMORS | MacRumors | Mac/iPhone troubleshooting, hardware issues | Apple diagnostics | REQUIRED |
| FORUM-TECHSPOT | TechSpot | Hardware troubleshooting, PC diagnostics | Laptop/hardware diagnostics | REQUIRED |
| FORUM-TOMS-HARDWARE | Tom's Hardware | PC hardware troubleshooting, component issues | Laptop/hardware diagnostics | REQUIRED |
| FORUM-ANANDTECH | AnandTech | Hardware analysis, troubleshooting | Hardware diagnostics | REQUIRED |
| FORUM-SPICEWORKS | Spiceworks | IT troubleshooting, network/device support tickets | Network/enterprise device diagnostics | REQUIRED |
| FORUM-BLEEPING-COMPUTER | BleepingComputer | Malware, Windows, troubleshooting guides | Phone/laptop/OS diagnostics | REQUIRED |
| FORUM-RED-HAT | Red Hat | Linux troubleshooting, enterprise device issues | Linux diagnostics | OPTIONAL |

## 4. Regulatory & safety bodies (known issues, recalls, safety)

| Source ID | Organization | What it provides | Relevance | Status |
|-----------|--------------|------------------|-----------|--------|
| REG-FCC | FCC | Device compliance, interference, radio issues | RF/Wi-Fi diagnostics | REQUIRED |
| REG-CPSC | CPSC | Product recalls, safety hazards | Device safety, battery issues | REQUIRED |
| REG-ETSI | ETSI | European telecom/radio standards | Network/RF diagnostics | REQUIRED |

## 5. Open datasets & research corpora (technical Q&A, troubleshooting)

| Source ID | Organization | What it provides | Relevance | Status |
|-----------|--------------|------------------|-----------|--------|
| DATA-STACKOVERFLOW | Stack Overflow | Technical Q&A (device, network, OS troubleshooting) | All domains | REQUIRED |
| DATA-SERVERFAULT | Stack Exchange (Server Fault) | Enterprise/network troubleshooting | Network diagnostics | REQUIRED |
| DATA-SUPERUSER | Stack Exchange (Super User) | Consumer hardware/software troubleshooting | All domains | REQUIRED |
| DATA-ANDROID-AOSP | AOSP | Android source, logs, error handling | Phone diagnostics | REQUIRED |
| DATA-LINUX-KERNEL | Linux Foundation | Kernel logs, error codes, drivers | Laptop/Linux diagnostics | REQUIRED |
| DATA-WINDOWS-DOCS | Microsoft Docs | Windows error codes, event logs, troubleshooting | Laptop/OS diagnostics | REQUIRED |
| DATA-APPLE-DEV | Apple Developer | OS logs, error codes, human interface | Apple device diagnostics | REQUIRED |
| DATA-WIRESHARK | Wireshark | Network capture references, protocol error references | Network diagnostics | REQUIRED |
| DATA-NMAP | Nmap | Port scan, service detection references | Network diagnostics | REQUIRED |

## 6. Agent & low-resource AI research (internet-sourced via AgentReach / YouTube / Reddit)

| Source ID | Organization / Channel | What it provides | Relevance | Status |
|-----------|------------------------|------------------|-----------|--------|
| RES-AGENTREACH-YT | AgentReach (YouTube transcripts) | Videos on building AI agents from scratch, low-resource LLM training, on-device inference | Ken architecture & training | REQUIRED |
| RES-AGENTREACH-REDDIT | AgentReach (Reddit) | r/LocalLLaMA, r/MachineLearning, r/techsupport, r/hardware, r/android, r/windows, r/linux, r/IoT, r/VoiceAI — real user problems & deployment advice | Real-world diagnostics & deployment | REQUIRED |
| RES-LLAMA-CPP | ggml-org / llama.cpp | On-device LLM inference, memory-mapped model loading, quantized models | Ken's local model engine | REQUIRED |
| RES-PIPER-TTS | Rhasspy / Piper | Offline TTS .onnx voices, multilingual | Ken voice output (opt-in) | REQUIRED |
| RES-VOSK-STT | Vosk | Offline speech-to-text models | Ken voice input (opt-in) | REQUIRED |
| RES-WHISPER-CPP | ggml-org / whisper.cpp | Offline speech-to-text (tiny/base) | Ken voice input alternative | OPTIONAL |

> Voice sources are for the opt-in offline voice skill only. They are never used for Ken's core reasoning brain.

## 7. i18n / localization (offline translation bundles)

| Source ID | Organization | What it provides | Relevance | Status |
|-----------|--------------|------------------|-----------|--------|
| I18N-CLDR | Unicode CLDR | Locale data, plurals, date/time formats | Multi-language UI | REQUIRED |
| I18N-VENDOR-MANUALS | Various vendors | Multilingual user manuals and support articles | Translated diagnostic content | REQUIRED |

## Traceability rule

Every fact, error code, blink code, and fix Ken returns must cite at least one Source ID from this file. `traceability_rate` (counters in `specs/FALLBACKS.md`) must be ≥ 98%. Zero unsourced facts are permitted in tested diagnostic output.

When adding a new source, research it via AgentReach for Claude Code (YouTube transcript, Reddit thread, technical blog, or vendor doc) and add it here with a source ID before using it in Ken.
