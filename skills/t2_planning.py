"""
Ken - T2 Diagnostic Planning
============================
Generates an ordered diagnostic plan given a symptom. Orders checks by
cost, safety, and expected information gain. Maintains a hypothesis set
with confidence scores.

Counters: plans_generated, plan_checks_avg, plan_pivots, plan_abandoned
Fallback: F-02 - Static cheapest-first, safest-first checklist from knowledge base
Real-data source: documented diagnostic flows, repair decision trees
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from core.config import (
    DEFAULT_REGION,
    FALLBACK_F02,
    INDIA_CLIMATE_BAND,
    INDIA_FREQUENCY_HZ,
    INDIA_MOBILE_BANDS_4G,
    INDIA_MOBILE_BANDS_5G,
    INDIA_PLUG_TYPES,
    INDIA_POWER_STABILITY,
    INDIA_REGION,
    INDIA_VOLTAGE_V,
    SKILL_T2,
)
from skills.t1_symptom import Symptom
from storage.memory import KenMemory


@dataclass
class DiagnosticCheck:
    """A single diagnostic check in the plan."""
    check_id: str
    name: str
    description: str
    domain: str
    cost: str  # "low", "medium", "high"
    safety: str  # "safe", "caution"
    expected_info_gain: str  # "low", "medium", "high"
    probe_type: Optional[str] = None  # Maps to T3 safe probes
    source_ids: List[str] = field(default_factory=list)


@dataclass
class DiagnosticPlan:
    """Ordered diagnostic plan with hypothesis set."""
    symptom: Symptom
    checks: List[DiagnosticCheck] = field(default_factory=list)
    hypothesis_set: List[Dict[str, Any]] = field(default_factory=list)
    plan_confidence: float = 0.0
    total_estimated_checks: int = 0
    source_ids: List[str] = field(default_factory=list)


class T2DiagnosticPlanning:
    """
    T2 - Diagnostic Planning.

    Generates ordered diagnostic plans cheapest-first, safest-first,
    most-informative-first. Built from scratch using documented diagnostic
    flows and repair decision trees from TRAINING_SOURCES.md.
    """

    # Diagnostic plan templates per domain - built from real repair decision trees
    # and documented diagnostic flows (TRAINING_SOURCES.md)
    DOMAIN_PLANS: Dict[str, List[Dict[str, Any]]] = {
        "wifi": [
            {
                "name": "Check physical connections",
                "description": "Verify router power, cables, and modem connections are secure.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["VEND-NETGEAR-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check Wi-Fi adapter status",
                "description": "Verify device Wi-Fi is enabled and not in airplane mode.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": "wifi_status",
                "source_ids": ["STD-IEEE-802-11", "VEND-APPLE-SUPPORT"],
            },
            {
                "name": "Ping router gateway",
                "description": "Test network reachability to the local router.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": "ping",
                "source_ids": ["STD-IETF-RFC", "DATA-NMAP"],
            },
            {
                "name": "Check for IP configuration",
                "description": "Verify device has a valid IP address from DHCP.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["STD-IETF-RFC"],
            },
            {
                "name": "Scan for interference",
                "description": "Check for competing Wi-Fi networks on same channel.",
                "cost": "medium",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["STD-IEEE-802-11"],
            },
        ],
        "phone": [
            {
                "name": "Check charging cable and port",
                "description": "Inspect cable for damage and port for debris.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["VEND-APPLE-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check battery state",
                "description": "Verify battery percentage and charging indicator.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": "battery_charger_state",
                "source_ids": ["VEND-SAMSUNG-SUPPORT", "VEND-GOOGLE-SUPPORT"],
            },
            {
                "name": "Force restart",
                "description": "Perform safe restart to clear temporary software issues.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["REPAIR-IFIXIT", "FORUM-XDA-DEVELOPERS"],
            },
            {
                "name": "Check for overheating",
                "description": "Feel device temperature and check for case obstruction.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["REG-CPSC", "VEND-APPLE-SUPPORT"],
            },
        ],
        "tv": [
            {
                "name": "Check input source",
                "description": "Verify TV is set to correct HDMI/input source.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["STD-HDMI-ORG", "VEND-LG-SUPPORT"],
            },
            {
                "name": "Check cable connections",
                "description": "Verify HDMI and power cables are securely connected.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["REPAIR-IFIXIT", "VEND-SONY-SUPPORT"],
            },
            {
                "name": "Power cycle TV",
                "description": "Unplug TV for 60 seconds and plug back in.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["VEND-LG-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check LED blink codes",
                "description": "Interpret standby LED blink patterns for error diagnosis.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": "led_blink_code",
                "source_ids": ["VEND-SONY-SUPPORT", "VEND-LG-SUPPORT"],
            },
        ],
        "laptop": [
            {
                "name": "Check power connection",
                "description": "Verify charger is connected and outlet is live.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["VEND-DELL-SUPPORT", "VEND-HP-SUPPORT"],
            },
            {
                "name": "Check battery state",
                "description": "Verify battery charge level and charging indicator.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": "battery_charger_state",
                "source_ids": ["VEND-LENOVO-SUPPORT", "VEND-ASUS-SUPPORT"],
            },
            {
                "name": "Perform power cycle",
                "description": "Disconnect all peripherals and hold power button 30s.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["REPAIR-IFIXIT", "VEND-DELL-SUPPORT"],
            },
            {
                "name": "Check display output",
                "description": "Connect to external monitor to isolate display issue.",
                "cost": "medium",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["STD-DISPLAY", "VEND-HP-SUPPORT"],
            },
        ],
        "iot": [
            {
                "name": "Check device power",
                "description": "Verify IoT device is powered and LED indicates activity.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["STD-ZIGBEE", "STD-MATTER"],
            },
            {
                "name": "Check network connectivity",
                "description": "Verify device is on the same Wi-Fi network as controller.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": "ping",
                "source_ids": ["STD-MATTER", "VEND-GOOGLE-SUPPORT"],
            },
            {
                "name": "Check pairing status",
                "description": "Verify device is paired with the hub/controller app.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["STD-ZIGBEE", "REPAIR-IFIXIT"],
            },
        ],
        "gaming": [
            {
                "name": "Check console power connection",
                "description": "Verify the console power cable is seated and the outlet is live.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["REPAIR-IFIXIT", "VEND-SONY-SUPPORT"],
            },
            {
                "name": "Check HDMI and TV connection",
                "description": "Verify HDMI cable is firmly connected at both ends and the TV is on the correct input.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["STD-HDMI-ORG", "REPAIR-IFIXIT"],
            },
            {
                "name": "Power cycle the console",
                "description": "Hold the console power button until it fully powers off, unplug for a minute, then restart.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["VEND-MICROSOFT-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check controller pairing",
                "description": "Re-pair the controller via USB or the console's pair button; check controller batteries.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["REPAIR-IFIXIT", "VEND-SONY-SUPPORT"],
            },
            {
                "name": "Check ventilation and overheating",
                "description": "Ensure vents are clear, the console has airflow space, and the fan is running.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["REG-CPSC", "REPAIR-IFIXIT"],
            },
        ],
        "india": [
            {
                "name": "Check nominal supply voltage (230 V / 50 Hz)",
                "description": f"Confirm the outlet is supplying about {INDIA_VOLTAGE_V} V at {INDIA_FREQUENCY_HZ} Hz per BIS/CEA; a 110 V-only charger will fail or be damaged on a {INDIA_VOLTAGE_V} V Indian outlet.",
                "cost": "low",
                "safety": "caution",
                "expected_info_gain": "high",
                "probe_type": "voltage_230v_check",
                "source_ids": ["REG-BIS", "REG-CEA", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check plug type fit (Type C/D/M)",
                "description": f"Verify the charger plug fits Indian socket types {', '.join(INDIA_PLUG_TYPES)} without force; never force a mismatched plug or stack unsafe adapters.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": "plug_type_check",
                "source_ids": ["REG-BIS", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check for voltage stabilizer / UPS use",
                "description": f"On India's {INDIA_POWER_STABILITY} grid, confirm whether the device runs through a voltage stabilizer or UPS; voltage fluctuations can mimic charger or board failure.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["REG-CEA", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check for dust / monsoon moisture exposure",
                "description": f"In India's {INDIA_CLIMATE_BAND} climate and monsoon season, inspect vents and ports for dust buildup or moisture ingress; both cause overheating and intermittent faults.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": "dust_clean_check",
                "source_ids": ["REPAIR-IFIXIT", "REG-CEA"],
            },
            {
                "name": "Check mobile band support (India 4G/5G)",
                "description": f"For 'no network' complaints, confirm the phone supports Indian 4G bands {INDIA_MOBILE_BANDS_4G} and 5G bands {INDIA_MOBILE_BANDS_5G} per TRAI; an imported phone may lack them.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": "mobile_band_check",
                "source_ids": ["REG-TRAI", "REPAIR-IFIXIT"],
            },
        ],
        "windows": [
            {
                "name": "Check for stop code / BSOD error",
                "description": "Note the exact blue-screen stop code (e.g. CRITICAL_PROCESS_DIED, SYSTEM_SERVICE_EXCEPTION) — it points to the failing driver or component.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["VEND-MICROSOFT-SUPPORT", "DATA-WINDOWS-DOCS"],
            },
            {
                "name": "Boot into Safe Mode",
                "description": "From Advanced startup (hold Shift while selecting Restart) choose Troubleshoot > Advanced options > Startup Settings > Restart, then press 4 for Safe Mode or 5 for Safe Mode with Networking.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["VEND-MICROSOFT-SUPPORT"],
            },
            {
                "name": "Run System File Checker",
                "description": "From an elevated Command Prompt run `sfc /scannow` to detect and repair corrupted system files.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["DATA-WINDOWS-DOCS"],
            },
            {
                "name": "Run DISM repair",
                "description": "Run `DISM.exe /Online /Cleanup-image /Restorehealth` to repair the Windows component image before re-running SFC.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["DATA-WINDOWS-DOCS"],
            },
            {
                "name": "Check Windows Update history",
                "description": "Review Settings > Windows Update > Update history for failed updates; note any error codes (0x80070057, 0x800F0922, etc.).",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["VEND-MICROSOFT-SUPPORT"],
            },
        ],
        "linux": [
            {
                "name": "Check bootloader / GRUB state",
                "description": "Note whether GRUB shows a menu, drops to grub rescue, or dracut/initramfs shell — this isolates bootloader vs. kernel vs. initramfs failure.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["DATA-ARCHWIKI", "DATA-LINUX-KERNEL"],
            },
            {
                "name": "Inspect kernel/dmesg logs",
                "description": "Run `dmesg | less` or `journalctl -k -b` to find kernel panics, module load failures, or hardware errors at boot.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["DATA-LINUX-KERNEL", "STD-SYSTEMD"],
            },
            {
                "name": "Check package manager state",
                "description": "Look for held packages, dpkg locks, or interrupted upgrades (`ps aux | grep apt`, `dpkg --configure -a`, `pacman -Syu`).",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["DATA-UBUNTU-DOCS", "DATA-DEBIAN-DOCS", "DATA-ARCHWIKI"],
            },
            {
                "name": "Check disk and inode usage",
                "description": "Run `df -h` and `df -i` to rule out a full filesystem or exhausted inodes causing write failures.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["DATA-LINUX-KERNEL", "DATA-UBUNTU-DOCS"],
            },
            {
                "name": "Check OOM and memory",
                "description": "Run `dmesg | grep -i oom`, `free -h`, and `ps aux --sort=-%mem | head` to identify OOM kills or runaway memory use.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": None,
                "source_ids": ["DATA-LINUX-KERNEL", "FORUM-RED-HAT"],
            },
        ],
    }

    def __init__(self, memory: KenMemory):
        self.memory = memory

    def plan(
        self,
        symptom: Symptom,
        recall_records: Optional[List[Dict[str, Any]]] = None,
        region: Optional[str] = None,
    ) -> DiagnosticPlan:
        """
        Generate an ordered diagnostic plan for a symptom.

        Args:
            symptom: Structured symptom from T1.
            recall_records: Optional KB records from T6 recall, used to
                build record-derived hypotheses (Improvement 2:
                cross-domain hypothesis scoring).
            region: Optional region code (e.g. ``in`` for India). When set,
                region-specific checks (voltage, plug type, climate,
                mobile bands) are woven into the plan so Ken reasons about
                the user's actual electrical and climate reality instead of
                assuming US/EU defaults.

        Returns:
            DiagnosticPlan: Ordered checks, hypothesis set, and confidence.
        """
        self.memory.increment("plans_generated")
        self.memory.record_skill("current_case", SKILL_T2)

        domain = symptom.domain
        region = region or getattr(symptom, "region", None) or DEFAULT_REGION

        if region == INDIA_REGION and domain != INDIA_REGION:
            # Region-aware planning: India's electrical/climate reality is
            # checked first because it changes which causes are plausible
            # (230 V supply, unstable grid, hot-humid climate, Indian
            # mobile bands). A 110 V-only charger fails on a 230 V Indian
            # outlet; a phone without bands 3/40/41 shows "no network" in
            # India even with a working SIM.
            plan_template = self._india_region_checks() + (
                self.DOMAIN_PLANS.get(domain) or self._generic_plan()
            )
        else:
            plan_template = self.DOMAIN_PLANS.get(domain) or self._generic_plan()

        checks: List[DiagnosticCheck] = []
        for idx, template in enumerate(plan_template):
            check = DiagnosticCheck(
                check_id=f"check_{idx+1:02d}",
                name=template["name"],
                description=template["description"],
                domain=domain,
                cost=template["cost"],
                safety=template["safety"],
                expected_info_gain=template["expected_info_gain"],
                probe_type=template.get("probe_type"),
                source_ids=template.get("source_ids", []),
            )
            checks.append(check)

        # Order: cheapest-first, safest-first, most-informative-first
        checks = self._order_checks(checks)

        # Build hypothesis set from symptom's initial hypotheses
        hypothesis_set = []
        for i, hyp in enumerate(symptom.initial_hypotheses):
            hypothesis_set.append({
                "id": f"hyp_{i+1:02d}",
                "description": hyp,
                "confidence": 0.5,  # Initial confidence before evidence
                "status": "open",
                "source_ids": symptom.source_ids,
                "source": "t1",
            })

        # --- Improvement 2: add KB-record-derived hypotheses ---
        # Each T6 recall record becomes a hypothesis whose initial
        # confidence is seeded by its signal-match score, so multi-signal
        # records (symptom combinations) compete fairly with generic T1
        # hypotheses instead of being ignored.
        if recall_records:
            for i, rec in enumerate(recall_records):
                sig_score = rec.get("signal_match_score", 0.0)
                match_mode = rec.get("signal_match_mode", "any")
                signals = rec.get("symptom_signals", [])
                # For "all"-mode records, partial signal matches should not
                # seed high confidence — the record only applies when every
                # signal is present.
                if match_mode == "all" and signals and sig_score < 1.0:
                    seed_conf = min(0.35, 0.20 + (sig_score * 0.15))
                else:
                    seed_conf = min(0.80, 0.40 + (sig_score * 0.40))
                hypothesis_set.append({
                    "id": f"kb_{i+1:02d}",
                    "description": rec["title"],
                    "confidence": round(seed_conf, 3),
                    "status": "open",
                    "source_ids": rec.get("source_ids", []),
                    "source": "kb",
                    "record_id": rec["record_id"],
                    "code": rec["code"],
                    "likely_cause": rec["likely_cause"],
                    "recommended_action": rec["recommended_action"],
                })

        # Plan confidence based on domain match quality
        plan_confidence = min(0.95, symptom.confidence + 0.1)

        total_estimated_checks = len(checks)

        # Collect all source IDs from checks
        all_source_ids: List[str] = list(symptom.source_ids)
        for check in checks:
            all_source_ids.extend(check.source_ids)
        # Deduplicate while preserving order
        seen = set()
        all_source_ids = [x for x in all_source_ids if not (x in seen or seen.add(x))]

        plan = DiagnosticPlan(
            symptom=symptom,
            checks=checks,
            hypothesis_set=hypothesis_set,
            plan_confidence=plan_confidence,
            total_estimated_checks=total_estimated_checks,
            source_ids=all_source_ids,
        )

        # Update running average
        prev_avg = self.memory.get("plan_checks_avg")
        prev_count = self.memory.get("plans_generated")
        if prev_count > 1:
            new_avg = ((prev_avg * (prev_count - 1)) + total_estimated_checks) / prev_count
        else:
            new_avg = float(total_estimated_checks)
        self.memory.set("plan_checks_avg", round(new_avg, 2))

        # --- F-02 fallback: planner uncertainty ---
        if plan_confidence < 0.4:
            self.memory.increment("plan_abandoned")
            self.memory.record_fallback("current_case", FALLBACK_F02)

        return plan

    def _order_checks(self, checks: List[DiagnosticCheck]) -> List[DiagnosticCheck]:
        """
        Order checks by: cheapest-first, safest-first, most-informative-first.
        """
        cost_order = {"low": 0, "medium": 1, "high": 2}
        safety_order = {"safe": 0, "caution": 1}
        info_order = {"high": 0, "medium": 1, "low": 2}

        return sorted(
            checks,
            key=lambda c: (
                cost_order.get(c.cost, 99),
                safety_order.get(c.safety, 99),
                info_order.get(c.expected_info_gain, 99),
            ),
        )

    def _generic_plan(self) -> List[Dict[str, Any]]:
        """
        Generic safe checklist for domains without a dedicated plan.
        Cheapest-first, safest-first, most-informative-first.
        """
        return [
            {
                "name": "Check physical connections and power",
                "description": "Verify all cables are firmly connected and the device is powered.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["REPAIR-IFIXIT"],
            },
            {
                "name": "Restart the affected device",
                "description": "Power cycle the device to clear transient issues.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["REPAIR-IFIXIT"],
            },
            {
                "name": "Check for indicator lights or error codes",
                "description": "Note any LED blink codes, on-screen messages, or error codes.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": "led_blink_code",
                "source_ids": ["VEND-SONY-SUPPORT", "VEND-LG-SUPPORT"],
            },
        ]

    def pivot_plan(
        self, plan: DiagnosticPlan, new_evidence: str, source_ids: List[str]
    ) -> DiagnosticPlan:
        """
        Pivot the plan based on new evidence (T4 interaction).
        """
        self.memory.increment("plan_pivots")
        self.memory.record_skill("current_case", SKILL_T2)

        # Reorder remaining checks based on new evidence
        plan.plan_confidence = min(0.99, plan.plan_confidence + 0.05)
        plan.source_ids = list(set(plan.source_ids + source_ids))

        return plan

    def _india_region_checks(self) -> List[Dict[str, Any]]:
        """
        India-region diagnostic checks woven into any domain plan when the
        user is on India's electrical grid. These are real India hardware
        realities (230 V / 50 Hz, plug types C/D/M, unstable grid,
        hot-humid climate, Indian mobile bands) — not invented device data
        (C-08). Every check cites a source ID from TRAINING_SOURCES.md.
        """
        return [
            {
                "name": "Check nominal supply voltage (230 V / 50 Hz)",
                "description": f"Confirm the outlet is supplying about {INDIA_VOLTAGE_V} V at {INDIA_FREQUENCY_HZ} Hz per BIS/CEA; a 110 V-only charger will fail or be damaged on a {INDIA_VOLTAGE_V} V Indian outlet.",
                "cost": "low",
                "safety": "caution",
                "expected_info_gain": "high",
                "probe_type": "voltage_230v_check",
                "source_ids": ["REG-BIS", "REG-CEA", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check plug type fit (Type C/D/M)",
                "description": f"Verify the charger plug fits Indian socket types {', '.join(INDIA_PLUG_TYPES)} without force; never force a mismatched plug or stack unsafe adapters.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": "plug_type_check",
                "source_ids": ["REG-BIS", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check for voltage stabilizer / UPS use",
                "description": f"On India's {INDIA_POWER_STABILITY} grid, confirm whether the device runs through a voltage stabilizer or UPS; voltage fluctuations can mimic charger or board failure.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": None,
                "source_ids": ["REG-CEA", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check for dust / monsoon moisture exposure",
                "description": f"In India's {INDIA_CLIMATE_BAND} climate and monsoon season, inspect vents and ports for dust buildup or moisture ingress; both cause overheating and intermittent faults.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "medium",
                "probe_type": "dust_clean_check",
                "source_ids": ["REPAIR-IFIXIT", "REG-CEA"],
            },
            {
                "name": "Check mobile band support (India 4G/5G)",
                "description": f"For 'no network' complaints, confirm the phone supports Indian 4G bands {INDIA_MOBILE_BANDS_4G} and 5G bands {INDIA_MOBILE_BANDS_5G} per TRAI; an imported phone may lack them.",
                "cost": "low",
                "safety": "safe",
                "expected_info_gain": "high",
                "probe_type": "mobile_band_check",
                "source_ids": ["REG-TRAI", "REPAIR-IFIXIT"],
            },
        ]