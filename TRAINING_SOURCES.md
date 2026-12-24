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
| VEND-NINTENDO-SUPPORT | Nintendo | Switch error codes, Joy-Con repair guides, charging and power troubleshooting | Gaming console diagnostics | REQUIRED |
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
| DOC-ARCH-LINUX | Arch Linux | Official wiki: sudo, file permissions, system administration | Linux diagnostics | OPTIONAL |
| DOC-UBUNTU | Ubuntu / Canonical | Official Ubuntu server and desktop documentation | Linux diagnostics | OPTIONAL |
| DOC-DEBIAN | Debian | Official Debian documentation and administrator's handbook | Linux diagnostics | OPTIONAL |
| DOC-FEDORA | Fedora / Red Hat | Official Fedora system administrator documentation | Linux diagnostics | OPTIONAL |
| DOC-GNU-GRUB | GNU | Official GRUB manual and boot-loader documentation | Linux boot diagnostics | OPTIONAL |
| DOC-KERNEL-ORG | Linux kernel.org | Official kernel documentation and kernel parameters | Linux kernel/boot diagnostics | OPTIONAL |
| DOC-DRACUT | dracut-ng / Fedora | Official dracut initramfs documentation | Linux initramfs diagnostics | OPTIONAL |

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
| DATA-ARCHWIKI | Arch Linux Wiki | wiki.archlinux.org — GRUB, systemd, drivers, Xorg/Wayland, SSH, permissions, pacman docs | Linux diagnostics | REQUIRED |
| DATA-UBUNTU-DOCS | Ubuntu Documentation | ubuntu.com — apt, networking, SSH, server administration guides | Linux diagnostics | REQUIRED |
| DATA-DEBIAN-DOCS | Debian Documentation | debian.org — dpkg, apt, logrotate, networking docs | Linux diagnostics | REQUIRED |
| DATA-FEDORA-DOCS | Fedora Docs | docs.fedoraproject.org — dracut, initramfs, networking docs | Linux diagnostics | REQUIRED |
| VEND-OPENSSH | OpenSSH | openssh.com — ssh, sshd, ssh-keygen manuals | SSH/remote access diagnostics | REQUIRED |
| STD-SYSTEMD | freedesktop.org | systemd, journalctl, systemd-resolved documentation | Linux service & logging diagnostics | REQUIRED |
| DATA-LINUXIZE | linuxize.com | Linux tutorials (GRUB rescue repair, dpkg lock fixes) | Linux diagnostics | OPTIONAL |

## 6. Agent & low-resource AI research (internet-sourced via AgentReach / YouTube / Reddit)

| Source ID | Organization / Channel | What it provides | Relevance | Status |
|-----------|------------------------|------------------|-----------|--------|
| RES-AGENTREACH-YT | AgentReach (YouTube transcripts) | Videos on building AI agents from scratch, low-resource LLM training, on-device inference | Ken architecture & training | REQUIRED |
| RES-AGENTREACH-REDDIT | AgentReach (Reddit) | r/LocalLLaMA, r/MachineLearning, r/techsupport, r/hardware, r/android, r/windows, r/linux, r/IoT, r/VoiceAI — real user problems & deployment advice | Real-world diagnostics & deployment | REQUIRED |
| RES-LLAMA-CPP | ggml-org / llama.cpp | On-device LLM inference, memory-mapped model loading, quantized models | Ken's local model engine | REQUIRED |
| RES-PIPER-TTS | Rhasspy / Piper | Offline TTS .onnx voices, multilingual | Ken voice output (opt-in) | REQUIRED |
| RES-VOSK-STT | Vosk | Offline speech-to-text models | Ken voice input (opt-in) | REQUIRED |
| RES-WHISPER-CPP | ggml-org / whisper.cpp | Offline speech-to-text (tiny/base) | Ken voice input alternative | OPTIONAL |
| RES-YT-DUKE-COMPUTATIONAL-THINKING | Duke Center for Computational Thinking (YouTube) | YouTube transcript: "Key 5 - AI Agents Explained: Plan, Act, Observe Loop & Real Risks" — plan/act/observe loop, agent adapts based on feedback, observes outcomes before proceeding | Agent architecture & training | OPTIONAL |
| RES-YT-GOOGLE-AI-EDGE | Google AI Edge / Cormac Brick (YouTube) | YouTube transcript: "From 46% to 90%: Fine-Tuning Tiny LLMs for On-Device Agents" — tiny LLMs <1B params, on-device inference, offline, Gemma Nano, MediaPipe/lighter TLM runtime | Ken's local model engine & low-RAM design | OPTIONAL |
| RES-YT-SAMUAI-PYTHON | SAMUAI (YouTube) | YouTube transcript: "Building an Autonomous AI Agent from Scratch in Python Step by Step" — agent built from scratch in Python, agent paradigm, LLM vs chain vs agent | Ken's built-from-scratch principle | OPTIONAL |
| RES-YT-TECHWITHTIM-AGENT-SCRATCH | Tech With Tim (YouTube) | YouTube video: "Build an AI Agent From Scratch in Python - Tutorial for Beginners" (youtube.com/watch?v=bTMPwUgLZf0, 1.1M views) — agent built from scratch in Python, plan/act/observe loop, agent architecture from scratch | Agent architecture & training | OPTIONAL |
| RES-YT-TECHWITHTIM-PURE-PYTHON | Tech With Tim (YouTube) | YouTube video: "Building AI Agents in Pure Python - Beginner Course" (youtube.com/watch?v=c9AnqCeyxbI, 292K views) — AI agents in pure Python, no third-party model wrapper, local-first agent design | Ken's built-from-scratch principle, C-01 | OPTIONAL |
| RES-YT-TECHWITHTIM-AGENTIC-HARNESS | Tech With Tim (YouTube) | YouTube video: "Build Your Own Agentic Harness in Python - Full Tutorial" (youtube.com/watch?v=H5o1P8RMiMw, 120K views) — agentic harness in Python, tool use, reflection loops | Agent architecture & training | OPTIONAL |
| RES-YT-TECHWITHTIM-LOCAL-AGENT | Tech With Tim (YouTube) | YouTube video: "Build a Local AI Agent in 10 Minutes using Python" (youtube.com/watch?v=ByWCsa8DbF8, 221K views) — local AI agent in Python, on-device inference | Ken's low-RAM, offline design | OPTIONAL |
| RES-ARXIV-OPENAI-GPT-3 | OpenAI / arXiv | "Language Models are Few-Shot Learners" (arXiv:2005.14165) — GPT-3 family pre-training on large web corpora; Ada (text-ada-001) is a member of the GPT-3 model family. Paper describes family-level training data and method only; OpenAI has not published an Ada-specific dataset, and none was located via AgentReach/web search. | Ken's training-from-scratch mandate (Ada lineage) | OPTIONAL |

> Voice sources are for the opt-in offline voice skill only. They are never used for Ken's core reasoning brain.

## 7. i18n / localization (offline translation bundles)

| Source ID | Organization | What it provides | Relevance | Status |
|-----------|--------------|------------------|-----------|--------|
| I18N-CLDR | Unicode CLDR | Locale data, plurals, date/time formats | Multi-language UI | REQUIRED |
| I18N-VENDOR-MANUALS | Various vendors | Multilingual user manuals and support articles | Translated diagnostic content | REQUIRED |

## 8. India regional (voltage, climate, mobile bands, regional standards)

India-specific hardware realities differ from US/EU defaults: 230 V / 50 Hz
supply (BIS / CEA), plug types C/D/M, hot-humid summers and monsoon
humidity, dusty air, an unstable grid with voltage fluctuations and load
shedding, and Indian 4G/5G bands (Jio / Airtel / Vi). Gadget diagnosis in
India must account for these — e.g. a 110 V-only charger will fail on a
230 V Indian outlet, and a phone without bands 3/40/41 shows "no network."
Records here cite Indian regulatory/standards bodies plus repair guidance.

| Source ID | Organization | What it provides | Relevance | Status |
|-----------|--------------|------------------|-----------|--------|
| REG-BIS | Bureau of Indian Standards | Indian electrical safety standards, 230 V / 50 Hz nominal supply, plug/socket standards | India power/voltage diagnostics | REQUIRED |
| REG-TRAI | Telecom Regulatory Authority of India | Mobile network regulations, SIM/porting rules, licensed 4G/5G bands | India mobile/network diagnostics | REQUIRED |
| REG-CEA | Central Electricity Authority | Electricity supply standards, grid stability, voltage fluctuation guidance | India power/inverter/UPS diagnostics | REQUIRED |

## Traceability rule

Every fact, error code, blink code, and fix Ken returns must cite at least one Source ID from this file. `traceability_rate` (counters in `specs/FALLBACKS.md`) must be ≥ 98%. Zero unsourced facts are permitted in tested diagnostic output.

When adding a new source, research it via AgentReach for Claude Code (YouTube transcript, Reddit thread, technical blog, or vendor doc) and add it here with a source ID before using it in Ken.
