"""
Ken - T3 Local Execution (Safe Probes)
======================================
Runs safe, non-destructive local probes: ping, port scan, Wi-Fi/adapter
status, log tail, battery/charger state, storage usage, LED/blink-code
interpretation. Never destructive without explicit logged user consent.

Counters: probes_run, probes_safe, probes_blocked, probe_failures
Fallback: F-03 - Skip unsafe probe, log block reason, proceed to next safest check
Real-data source: vendor service procedures, safe-command allowlists
Built from scratch - no third-party model API for this reasoning.
"""

import platform
import socket
import subprocess
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

from core.config import (
    DESTRUCTIVE_ACTIONS,
    FALLBACK_F03,
    REQUIRE_EXPLICIT_CONSENT,
    SAFE_PROBES,
    SKILL_T3,
)
from storage.memory import KenMemory


@dataclass
class ProbeResult:
    """Result of a single probe execution."""
    probe_id: str
    probe_type: str
    success: bool
    output: str
    error: Optional[str]
    safe: bool
    source_ids: List[str]


class T3LocalExecution:
    """
    T3 - Local Execution (Safe Probes).

    Executes allowlisted, non-destructive local probes. Every probe
    execution is logged to the memory layer. Destructive actions require
    explicit, logged user consent (C-10).
    """

    # Safe command allowlist - mapped from SAFE_PROBES in config.
    # Each entry names the probe and, where a raw command is available,
    # the command template and its real-data source IDs.
    PROBE_COMMANDS: Dict[str, Dict[str, Any]] = {
        "ping": {
            "command_template": ["ping", "-n", "1", "-w", "3000", "{target}"]
            if platform.system() == "Windows"
            else ["ping", "-c", "1", "-W", "3", "{target}"],
            "safe": True,
            "source_ids": ["STD-IETF-RFC", "DATA-NMAP"],
        },
        "port_scan": {
            "command_template": None,  # Done via socket, not subprocess
            "safe": True,
            "source_ids": ["DATA-NMAP"],
        },
        "wifi_status": {
            "command_template": None,  # Platform-specific API / user-guided
            "safe": True,
            "source_ids": ["STD-IEEE-802-11"],
        },
        "adapter_status": {
            "command_template": ["ip", "addr"]
            if platform.system() == "Linux"
            else ["netsh", "interface", "show", "interface"],
            "safe": True,
            "source_ids": ["STD-IETF-RFC"],
        },
        "log_tail": {
            "command_template": ["tail", "-n", "20", "/var/log/syslog"],
            "safe": True,
            "source_ids": ["DATA-LINUX-KERNEL"],
        },
        "battery_charger_state": {
            "command_template": None,  # Platform-specific / user-guided
            "safe": True,
            "source_ids": ["VEND-APPLE-SUPPORT", "REG-CPSC"],
        },
        "storage_usage": {
            "command_template": ["df", "-h"],
            "safe": True,
            "source_ids": ["REPAIR-IFIXIT"],
        },
        "led_blink_code": {
            "command_template": None,  # User-guided visual interpretation
            "safe": True,
            "source_ids": ["VEND-SONY-SUPPORT", "VEND-LG-SUPPORT"],
        },
    }

    def __init__(self, memory: KenMemory):
        self.memory = memory
        # Log of destructive actions for which explicit consent was given (C-10 audit)
        self._destructive_consent_logged: List[str] = []

    def execute_probe(
        self,
        probe_type: str,
        target: Optional[str] = None,
        case_id: str = "current_case",
        user_consent: bool = False,
    ) -> ProbeResult:
        """
        Execute a safe local probe.

        Args:
            probe_type: Type of probe (must be in SAFE_PROBES).
            target: Optional target (e.g., IP address for ping).
            case_id: Case ID for logging fallbacks and skill use.
            user_consent: Whether user has explicitly consented (required
                for destructive actions per C-10).

        Returns:
            ProbeResult: Result of the probe execution.
        """
        probe_id = f"probe_{probe_type}"

        # --- Safety check: probe must be in the allowlist ---
        if probe_type not in SAFE_PROBES:
            self.memory.increment("probes_blocked")
            self.memory.record_fallback(case_id, FALLBACK_F03)
            self.memory.record_skill(case_id, SKILL_T3)
            return ProbeResult(
                probe_id=probe_id,
                probe_type=probe_type,
                success=False,
                output="",
                error=f"Probe type '{probe_type}' not in safe allowlist",
                safe=False,
                source_ids=[],
            )

        # --- Destructive action guardrail (C-10) ---
        if probe_type in DESTRUCTIVE_ACTIONS:
            if not REQUIRE_EXPLICIT_CONSENT or not user_consent:
                self.memory.increment("probes_blocked")
                self.memory.record_fallback(case_id, FALLBACK_F03)
                return ProbeResult(
                    probe_id=probe_id,
                    probe_type=probe_type,
                    success=False,
                    output="",
                    error="Destructive action requires explicit user consent",
                    safe=False,
                    source_ids=[],
                )
            self._destructive_consent_logged.append(probe_id)

        self.memory.increment("probes_run")
        self.memory.record_skill(case_id, SKILL_T3)

        # --- Execute probe ---
        probe_config = self.PROBE_COMMANDS.get(probe_type, {})
        source_ids = probe_config.get("source_ids", [])

        try:
            result = self._run_probe(probe_type, target, probe_config)
            self.memory.increment("probes_safe")
            return result
        except Exception as exc:
            self.memory.increment("probe_failures")
            return ProbeResult(
                probe_id=probe_id,
                probe_type=probe_type,
                success=False,
                output="",
                error=str(exc),
                safe=True,
                source_ids=source_ids,
            )

    def _run_probe(
        self,
        probe_type: str,
        target: Optional[str],
        config: Dict[str, Any],
    ) -> ProbeResult:
        """Internal probe execution dispatcher."""
        source_ids = config.get("source_ids", [])

        if probe_type == "ping" and target:
            return self._run_ping(target, source_ids)
        if probe_type == "port_scan" and target:
            return self._run_port_scan(target, source_ids)
        if probe_type == "adapter_status":
            return self._run_adapter_status(source_ids)
        if probe_type == "storage_usage":
            return self._run_storage_usage(source_ids)
        if probe_type == "wifi_status":
            return ProbeResult(
                probe_id="probe_wifi_status",
                probe_type="wifi_status",
                success=True,
                output="Wi-Fi status check: user-guided visual inspection "
                       "(adapter status via adapter_status probe)",
                error=None,
                safe=True,
                source_ids=source_ids,
            )
        if probe_type == "battery_charger_state":
            return ProbeResult(
                probe_id="probe_battery_state",
                probe_type="battery_charger_state",
                success=True,
                output="Battery/charger state check: user-guided visual inspection",
                error=None,
                safe=True,
                source_ids=source_ids,
            )
        if probe_type == "led_blink_code":
            return ProbeResult(
                probe_id="probe_led_blink",
                probe_type="led_blink_code",
                success=True,
                output="LED blink code: user-guided visual interpretation "
                       "(see vendor service manual for blink patterns)",
                error=None,
                safe=True,
                source_ids=source_ids,
            )
        if probe_type == "log_tail":
            return self._run_log_tail(source_ids)

        return ProbeResult(
            probe_id=f"probe_{probe_type}",
            probe_type=probe_type,
            success=False,
            output="",
            error=f"No implementation for probe type: {probe_type}",
            safe=True,
            source_ids=source_ids,
        )

    # ------------------------------------------------------------------
    # Individual probe implementations
    # ------------------------------------------------------------------
    def _run_ping(self, target: str, source_ids: List[str]) -> ProbeResult:
        """Ping a target host."""
        template = self.PROBE_COMMANDS["ping"]["command_template"]
        cmd = [part.format(target=target) if "{target}" in part else part
               for part in template]
        try:
            result = subprocess.run(
                cmd, capture_output=True, text=True, timeout=10
            )
            return ProbeResult(
                probe_id="probe_ping",
                probe_type="ping",
                success=result.returncode == 0,
                output=result.stdout.strip() or result.stderr.strip(),
                error=None if result.returncode == 0 else result.stderr.strip(),
                safe=True,
                source_ids=source_ids,
            )
        except subprocess.TimeoutExpired:
            return ProbeResult(
                probe_id="probe_ping",
                probe_type="ping",
                success=False,
                output="",
                error="Ping timeout",
                safe=True,
                source_ids=source_ids,
            )

    def _run_port_scan(self, target: str, source_ids: List[str]) -> ProbeResult:
        """Scan common ports on a target host."""
        common_ports = [80, 443, 22, 21, 25, 53, 110, 143, 993, 995]
        open_ports = []
        for port in common_ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            try:
                if sock.connect_ex((target, port)) == 0:
                    open_ports.append(port)
            finally:
                sock.close()
        return ProbeResult(
            probe_id="probe_port_scan",
            probe_type="port_scan",
            success=True,
            output=f"Open ports on {target}: {open_ports if open_ports else 'none'}",
            error=None,
            safe=True,
            source_ids=source_ids,
        )

    def _run_adapter_status(self, source_ids: List[str]) -> ProbeResult:
        """Check network adapter status."""
        cmd = self.PROBE_COMMANDS["adapter_status"]["command_template"]
        if cmd is None:
            return ProbeResult(
                probe_id="probe_adapter",
                probe_type="adapter_status",
                success=False,
                output="",
                error="No adapter status command available on this platform",
                safe=True,
                source_ids=source_ids,
            )
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            return ProbeResult(
                probe_id="probe_adapter",
                probe_type="adapter_status",
                success=result.returncode == 0,
                output=result.stdout.strip()[:500],
                error=None if result.returncode == 0 else result.stderr.strip(),
                safe=True,
                source_ids=source_ids,
            )
        except FileNotFoundError:
            return ProbeResult(
                probe_id="probe_adapter",
                probe_type="adapter_status",
                success=False,
                output="",
                error="Network adapter command not found",
                safe=True,
                source_ids=source_ids,
            )

    def _run_storage_usage(self, source_ids: List[str]) -> ProbeResult:
        """Check disk storage usage."""
        try:
            result = subprocess.run(
                ["df", "-h"], capture_output=True, text=True, timeout=10
            )
            return ProbeResult(
                probe_id="probe_storage",
                probe_type="storage_usage",
                success=result.returncode == 0,
                output=result.stdout.strip()[:500],
                error=None if result.returncode == 0 else result.stderr.strip(),
                safe=True,
                source_ids=source_ids,
            )
        except FileNotFoundError:
            return ProbeResult(
                probe_id="probe_storage",
                probe_type="storage_usage",
                success=False,
                output="",
                error="df command not found",
                safe=True,
                source_ids=source_ids,
            )

    def _run_log_tail(self, source_ids: List[str]) -> ProbeResult:
        """Tail system logs where accessible."""
        log_paths = ["/var/log/syslog", "/var/log/messages"]
        for path in log_paths:
            try:
                result = subprocess.run(
                    ["tail", "-n", "10", path],
                    capture_output=True, text=True, timeout=5
                )
                if result.returncode == 0:
                    return ProbeResult(
                        probe_id="probe_log_tail",
                        probe_type="log_tail",
                        success=True,
                        output=result.stdout.strip()[:500],
                        error=None,
                        safe=True,
                        source_ids=source_ids,
                    )
            except FileNotFoundError:
                continue
        return ProbeResult(
            probe_id="probe_log_tail",
            probe_type="log_tail",
            success=False,
            output="",
            error="No system log accessible",
            safe=True,
            source_ids=source_ids,
        )

    def request_destructive_consent(self, action: str) -> bool:
        """
        Record explicit user consent for a destructive action (C-10).
        Returns True only if the action is a known destructive action.
        The actual consent decision is made by the UI/orchestration layer
        and passed via user_consent to execute_probe.
        """
        if action not in DESTRUCTIVE_ACTIONS:
            return False
        self._destructive_consent_logged.append(action)
        return True
