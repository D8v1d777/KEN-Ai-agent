"""
Ken - T1 Symptom Interpretation
===============================
Maps a user's free-form complaint to a structured technical symptom:
domain, device type, severity, and initial hypothesis set.

Counters: symptoms_interpreted, interpretation_confidence_avg, interpretation_fallbacks
Fallback: F-01 - Rule-based keyword/domain matcher when model confidence < threshold
Real-data source: vendor symptom taxonomies, support ticket categorizations,
                  internet-sourced repair data (see TRAINING_SOURCES.md)

Built from scratch - no third-party model API for this reasoning.
"""

import re
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from core.config import (
    DOMAINS,
    SEVERITY_LEVELS,
    SKILL_T1,
    CONFIDENCE_THRESHOLD_RESOLVE,
    FALLBACK_F01,
)
from storage.memory import KenMemory


@dataclass
class Symptom:
    """Structured technical symptom output from T1."""
    raw_complaint: str
    domain: str
    device_type: Optional[str]
    severity: str
    confidence: float
    initial_hypotheses: List[str] = field(default_factory=list)
    source_ids: List[str] = field(default_factory=list)


class T1SymptomInterpretation:
    """
    T1 - Symptom Interpretation.

    Interprets free-form user complaints into structured technical symptoms.
    Uses keyword/domain matching (built from scratch, real data from
    TRAINING_SOURCES.md) with confidence scoring.
    """

    # Domain keyword mappings - built from real vendor symptom taxonomies
    # and internet-sourced repair data (TRAINING_SOURCES.md)
    DOMAIN_KEYWORDS: Dict[str, List[str]] = {
        "wifi": [
            "wifi", "wi-fi", "wireless", "router", "internet", "network",
            "connection", "signal", "modem", "ssid", "ethernet",
        ],
        "phone": [
            "phone", "smartphone", "mobile", "iphone", "android", "galaxy",
            "pixel", "call", "text", "sms", "battery drain", "overheat",
        ],
        "tv": [
            "tv", "television", "screen", "hdmi", "display", "picture",
            "no signal", "input", "source", "remote", "standby",
        ],
        "laptop": [
            "laptop", "notebook", "computer", "pc", "macbook", "boot",
            "startup", "shutdown", "keyboard", "trackpad", "screen",
        ],
        "iot": [
            "iot", "smart home", "smart bulb", "smart plug", "camera",
            "doorbell", "thermostat", "zigbee", "matter", "bluetooth",
        ],
        "networking": [
            "network", "lan", "wan", "dns", "dhcp", "ip address", "ping",
            "port", "firewall", "switch", "access point",
        ],
        "peripheral": [
            "printer", "scanner", "mouse", "keyboard", "webcam",
            "headset", "usb", "bluetooth device",
        ],
        "power": [
            "power", "charger", "charging", "battery", "plug", "outlet",
            "won't turn on", "dead", "no power",
        ],
        "display": [
            "display", "monitor", "screen", "flicker", "blank", "black screen",
            "resolution", "hdmi", "vga", "displayport",
        ],
        "audio": [
            "audio", "sound", "speaker", "microphone", "headphone",
            "no sound", "volume", "mute", "distortion",
        ],
    }

    # Severity keyword mappings
    SEVERITY_KEYWORDS: Dict[str, List[str]] = {
        "critical": [
            "not working", "dead", "won't turn on", "no power",
            "smoke", "burning", "fire", "crash", "broken",
        ],
        "high": [
            "no signal", "no picture", "no sound", "no internet",
            "won't boot", "overheat", "freeze", "crash",
        ],
        "medium": [
            "slow", "flicker", "distortion", "intermittent",
            "sometimes", "occasionally",
        ],
        "low": [
            "question", "how to", "settings", "configure", "help",
        ],
    }

    def __init__(self, memory: KenMemory):
        self.memory = memory

    def interpret(self, raw_complaint: str) -> Symptom:
        """
        Interpret a free-form user complaint into a structured symptom.

        Args:
            raw_complaint: User's free-form text description of the problem.

        Returns:
            Symptom: Structured symptom with domain, device type, severity,
                     confidence, and initial hypotheses.
        """
        self.memory.increment("symptoms_interpreted")
        self.memory.record_skill("current_case", SKILL_T1)

        text = raw_complaint.lower().strip()

        # --- Domain detection ---
        domain_scores: Dict[str, int] = {}
        for domain, keywords in self.DOMAIN_KEYWORDS.items():
            score = sum(1 for kw in keywords if kw in text)
            if score > 0:
                domain_scores[domain] = score

        if domain_scores:
            domain = max(domain_scores, key=domain_scores.get)
            domain_confidence = min(0.95, 0.5 + (domain_scores[domain] * 0.1))
        else:
            domain = "networking"  # Safe default domain
            domain_confidence = 0.3

        # --- Device type detection ---
        device_type = self._detect_device_type(text, domain)

        # --- Severity detection ---
        severity = self._detect_severity(text)

        # --- Overall confidence ---
        confidence = self._compute_confidence(
            domain_confidence, device_type is not None, severity
        )

        # --- Initial hypotheses ---
        initial_hypotheses = self._generate_initial_hypotheses(domain, text)

        # --- Source citations (real data from TRAINING_SOURCES.md) ---
        source_ids = self._cite_sources(domain)

        symptom = Symptom(
            raw_complaint=raw_complaint,
            domain=domain,
            device_type=device_type,
            severity=severity,
            confidence=confidence,
            initial_hypotheses=initial_hypotheses,
            source_ids=source_ids,
        )

        # Update running average confidence
        prev_avg = self.memory.get("interpretation_confidence_avg")
        prev_count = self.memory.get("symptoms_interpreted")
        if prev_count > 1:
            new_avg = ((prev_avg * (prev_count - 1)) + confidence) / prev_count
        else:
            new_avg = confidence
        self.memory.set("interpretation_confidence_avg", round(new_avg, 3))

        # --- F-01 fallback: low confidence ---
        if confidence < 0.4:
            self.memory.increment("interpretation_fallbacks")
            self.memory.record_fallback("current_case", FALLBACK_F01)
            # Rule-based keyword matcher already applied above;
            # if still low, escalate path is handled by the orchestration layer.

        return symptom

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------
    def _detect_device_type(self, text: str, domain: str) -> Optional[str]:
        """Detect device type from text and domain."""
        device_patterns: Dict[str, List[str]] = {
            "phone": ["iphone", "galaxy", "pixel", "android", "smartphone", "mobile"],
            "laptop": ["laptop", "macbook", "notebook", "computer", "pc"],
            "tv": ["tv", "television", "smart tv"],
            "router": ["router", "modem", "access point"],
            "printer": ["printer", "scanner"],
            "iot_device": ["smart bulb", "smart plug", "camera", "doorbell", "thermostat"],
        }
        for device, keywords in device_patterns.items():
            if any(kw in text for kw in keywords):
                return device
        return None

    def _detect_severity(self, text: str) -> str:
        """Detect severity from text."""
        for severity in ["critical", "high", "medium", "low"]:
            for kw in self.SEVERITY_KEYWORDS.get(severity, []):
                if kw in text:
                    return severity
        return "medium"

    def _compute_confidence(
        self, domain_confidence: float, has_device: bool, severity: str
    ) -> float:
        """Compute overall interpretation confidence."""
        conf = domain_confidence
        if has_device:
            conf += 0.1
        if severity == "critical":
            conf += 0.05
        return min(0.99, round(conf, 3))

    def _generate_initial_hypotheses(self, domain: str, text: str) -> List[str]:
        """Generate initial hypotheses based on domain and text."""
        hypotheses_map: Dict[str, List[str]] = {
            "wifi": [
                "Router not connected to ISP",
                "Wi-Fi adapter disabled",
                "Incorrect network credentials",
                "Signal interference",
            ],
            "phone": [
                "Battery drain from background app",
                "Charging port issue",
                "Software crash",
            ],
            "tv": [
                "Wrong input source selected",
                "HDMI cable loose or faulty",
                "Power board issue",
            ],
            "laptop": [
                "Power adapter not connected",
                "Battery depleted",
                "Display driver issue",
            ],
            "iot": [
                "Device not on same network",
                "Firmware outdated",
                "Pairing failed",
            ],
            "networking": [
                "IP configuration issue",
                "DNS resolution failure",
                "Hardware connection loose",
            ],
            "peripheral": [
                "Driver not installed",
                "Connection cable loose",
                "Device not powered",
            ],
            "power": [
                "Charger faulty",
                "Battery degraded",
                "Power outlet dead",
            ],
            "display": [
                "Cable disconnected",
                "Display driver issue",
                "Hardware failure",
            ],
            "audio": [
                "Volume muted",
                "Driver issue",
                "Hardware speaker failure",
            ],
        }
        return hypotheses_map.get(domain, ["Unknown cause - needs further diagnosis"])

    def _cite_sources(self, domain: str) -> List[str]:
        """Cite training sources for domain-specific interpretation."""
        # These source IDs reference TRAINING_SOURCES.md
        source_map: Dict[str, List[str]] = {
            "wifi": ["STD-IEEE-802-11", "VEND-NETGEAR-SUPPORT", "REPAIR-IFIXIT"],
            "phone": ["VEND-APPLE-SUPPORT", "VEND-SAMSUNG-SUPPORT", "FORUM-XDA-DEVELOPERS"],
            "tv": ["VEND-LG-SUPPORT", "VEND-SONY-SUPPORT", "REPAIR-IFIXIT"],
            "laptop": ["VEND-DELL-SUPPORT", "VEND-HP-SUPPORT", "VEND-LENOVO-SUPPORT"],
            "iot": ["STD-ZIGBEE", "STD-MATTER", "VEND-GOOGLE-SUPPORT"],
            "networking": ["STD-IETF-RFC", "VEND-CISCO-SUPPORT", "DATA-WIRESHARK"],
            "peripheral": ["VEND-HP-PRINTER", "REPAIR-IFIXIT"],
            "power": ["VEND-APPLE-SUPPORT", "REG-CPSC"],
            "display": ["STD-DISPLAY", "STD-HDMI-ORG", "REPAIR-IFIXIT"],
            "audio": ["REPAIR-IFIXIT", "FORUM-TECHSPOT"],
        }
        return source_map.get(domain, ["REPAIR-IFIXIT"])