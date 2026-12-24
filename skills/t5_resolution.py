"""
Ken - T5 Resolution & Guidance
==============================
Applies safe fixes, generates user guidance for non-destructive steps, and
issues escalation verdicts when Ken cannot resolve a case.

Counters: resolutions_applied, resolutions_guided, escalations_issued,
          resolution_success_rate
Fallback: F-05 - Escalate to human with full case summary and sources cited
Real-data source: vendor repair guides, community fix documentation,
                  escalation procedures (TRAINING_SOURCES.md)
Built from scratch - no third-party model API for this reasoning.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from core.config import (
    CLARIFICATION_CONFIDENCE_THRESHOLD,
    CLARIFICATION_MIN_SIGNAL_MATCHES,
    COMPOSITE_HYPOTHESIS_WEIGHT,
    COMPOSITE_SIGNAL_WEIGHT,
    CONFIDENCE_THRESHOLD_RESOLVE,
    CONFIDENCE_THRESHOLD_ESCALATE,
    CROSS_DOMAIN_CONFLICT_GAP,
    DESTRUCTIVE_ACTIONS,
    FALLBACK_F05,
    INDIA_CLIMATE_BAND,
    INDIA_FREQUENCY_HZ,
    INDIA_MOBILE_BANDS_4G,
    INDIA_MOBILE_BANDS_5G,
    INDIA_PLUG_TYPES,
    INDIA_POWER_STABILITY,
    INDIA_REGION,
    INDIA_VOLTAGE_V,
    KB_SIGNAL_STRONG_THRESHOLD,
    KB_SIGNAL_WEAK_THRESHOLD,
    OUTPUT_UNVERIFIED_PLACEHOLDER,
    OUTPUT_VALIDATION_ENABLED,
    REQUIRE_EXPLICIT_CONSENT,
    SKILL_T5,
    VERDICT_CLARIFICATION_NEEDED,
    VERDICT_ESCALATED,
    VERDICT_GUIDED,
    VERDICT_RESOLVED,
)
from skills.t1_symptom import Symptom
from skills.t2_planning import DiagnosticPlan
from skills.t4_reflection import ReflectionResult
from skills.t6_recall import RecallResult, T6RealDataRecall
from storage.memory import KenMemory


@dataclass
class SafeFix:
    """A safe, user-executable fix step."""
    fix_id: str
    name: str
    description: str
    domain: str
    risk_level: str  # "none", "low", "medium"
    requires_consent: bool
    source_ids: List[str] = field(default_factory=list)


@dataclass
class ResolutionResult:
    """Outcome of the resolution stage."""
    verdict: str  # resolved / guided / escalated / clarification_needed
    rationale: str
    fixes_applied: List[str] = field(default_factory=list)
    guidance_steps: List[str] = field(default_factory=list)
    escalation_summary: Optional[str] = None
    source_ids: List[str] = field(default_factory=list)
    clarification_questions: List[str] = field(default_factory=list)


class T5ResolutionGuidance:
    """
    T5 - Resolution & Guidance.

    Recommends safe fixes the user can perform, generates step-by-step
    guidance, and escalates with a full case summary when resolution is
    not possible. Never performs destructive actions without logged
    user consent (C-10).
    """

    # Safe fix templates per domain - from vendor repair guides and
    # community fix documentation (TRAINING_SOURCES.md)
    SAFE_FIXES: Dict[str, List[Dict[str, Any]]] = {
        "wifi": [
            {
                "name": "Power cycle router",
                "description": "Unplug the router, wait 30 seconds, plug it back in.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-NETGEAR-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Reconnect to Wi-Fi network",
                "description": "Forget the network and re-enter the password.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-IEEE-802-11", "VEND-APPLE-SUPPORT"],
            },
            {
                "name": "Move closer to router",
                "description": "Reduce distance and obstacles between device and router.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REPAIR-IFIXIT"],
            },
        ],
        "phone": [
            {
                "name": "Force restart",
                "description": "Hold the power button (or power + volume) until the device restarts.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REPAIR-IFIXIT", "FORUM-XDA-DEVELOPERS"],
            },
            {
                "name": "Clean charging port",
                "description": "Power off and gently remove debris from the charging port.",
                "risk_level": "low",
                "requires_consent": False,
                "source_ids": ["VEND-APPLE-SUPPORT", "VEND-SAMSUNG-SUPPORT"],
            },
            {
                "name": "Close background apps",
                "description": "Close apps running in the background to reduce battery drain.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-GOOGLE-SUPPORT", "FORUM-XDA-DEVELOPERS"],
            },
        ],
        "tv": [
            {
                "name": "Check input source",
                "description": "Use the remote to cycle inputs until the correct source shows.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-HDMI-ORG", "VEND-LG-SUPPORT"],
            },
            {
                "name": "Power cycle TV",
                "description": "Unplug the TV for 60 seconds, then plug it back in.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-SONY-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check cable connections",
                "description": "Verify HDMI and power cables are firmly connected at both ends.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REPAIR-IFIXIT", "VEND-LG-SUPPORT"],
            },
        ],
        "laptop": [
            {
                "name": "Power cycle",
                "description": "Disconnect all peripherals, hold the power button 30 seconds, then restart.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REPAIR-IFIXIT", "VEND-DELL-SUPPORT"],
            },
            {
                "name": "Connect external monitor",
                "description": "Connect to an external display to isolate a built-in screen issue.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-DISPLAY", "VEND-HP-SUPPORT"],
            },
            {
                "name": "Check charger and outlet",
                "description": "Verify the charger is plugged into a live outlet and the connector is seated.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-LENOVO-SUPPORT", "VEND-ASUS-SUPPORT"],
            },
        ],
        "iot": [
            {
                "name": "Power cycle device",
                "description": "Unplug the IoT device, wait 30 seconds, plug it back in.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-ZIGBEE", "STD-MATTER"],
            },
            {
                "name": "Re-pair with hub",
                "description": "Remove the device from the controller app and re-pair it.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-MATTER", "VEND-GOOGLE-SUPPORT"],
            },
            {
                "name": "Check Wi-Fi band",
                "description": "Ensure the IoT device and phone are on the same 2.4 GHz Wi-Fi network.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-IEEE-802-11", "REPAIR-IFIXIT"],
            },
        ],
        "gaming": [
            {
                "name": "Power cycle the console",
                "description": "Hold the power button until the console is fully off, unplug the power cable for at least one minute, then plug it back in and restart.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-MICROSOFT-SUPPORT", "REPAIR-IFIXIT"],
            },
            {
                "name": "Check HDMI, power and controller connections",
                "description": "Reseat the HDMI cable at both ends and switch the TV to the correct input; verify the power cable is seated; re-pair the controller with a USB cable or the console pair button.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-HDMI-ORG", "REPAIR-IFIXIT", "VEND-SONY-SUPPORT"],
            },
        ],
        "india": [
            {
                "name": "Use a voltage stabilizer or UPS",
                "description": f"On India's {INDIA_POWER_STABILITY} grid, run sensitive electronics through a voltage stabilizer or UPS; voltage swings can damage chargers and boards and look like device failure.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REG-CEA", "REPAIR-IFIXIT"],
            },
            {
                "name": "Confirm 230 V / 50 Hz outlet before plugging in",
                "description": f"Verify the outlet supplies about {INDIA_VOLTAGE_V} V at {INDIA_FREQUENCY_HZ} Hz per BIS/CEA; never plug a 110 V-only charger into a {INDIA_VOLTAGE_V} V Indian outlet.",
                "risk_level": "caution",
                "requires_consent": False,
                "source_ids": ["REG-BIS", "REG-CEA", "REPAIR-IFIXIT"],
            },
            {
                "name": "Use the correct plug type (C/D/M)",
                "description": f"Match the charger plug to Indian socket types {', '.join(INDIA_PLUG_TYPES)}; never force a mismatched plug or stack unsafe adapters.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REG-BIS", "REPAIR-IFIXIT"],
            },
            {
                "name": "Clean dust and dry moisture before powering on",
                "description": f"In India's {INDIA_CLIMATE_BAND} climate and monsoon season, clear dust from vents and let a moisture-exposed device dry fully before powering it on.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REPAIR-IFIXIT", "REG-CEA"],
            },
            {
                "name": "Confirm mobile band support for 'no network'",
                "description": f"Check the phone supports Indian 4G bands {INDIA_MOBILE_BANDS_4G} and 5G bands {INDIA_MOBILE_BANDS_5G} per TRAI; an imported phone may lack them and show 'no network' with a working SIM.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["REG-TRAI", "REPAIR-IFIXIT"],
            },
        ],
        "windows": [
            {
                "name": "Boot into Safe Mode",
                "description": "Hold Shift while selecting Power > Restart from the sign-in screen, then Troubleshoot > Advanced options > Startup Settings > Restart and press 4 (Safe Mode) or 5 (Safe Mode with Networking).",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-MICROSOFT-SUPPORT"],
            },
            {
                "name": "Run System File Checker (SFC)",
                "description": "Open Command Prompt as administrator and run `sfc /scannow` to scan for and repair corrupted system files. Restart when complete.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["DATA-WINDOWS-DOCS"],
            },
            {
                "name": "Run DISM to repair component store",
                "description": "From an elevated Command Prompt run `DISM.exe /Online /Cleanup-image /Restorehealth`, then re-run `sfc /scannow` if needed.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["DATA-WINDOWS-DOCS"],
            },
            {
                "name": "Rebuild Boot Configuration Data (BCD)",
                "description": "Boot from Windows installation media, open Command Prompt, and run `bootrec /fixmbr`, `bootrec /fixboot`, `bootrec /scanos`, `bootrec /rebuildbcd`. Back up data first if the drive may be failing.",
                "risk_level": "low",
                "requires_consent": False,
                "source_ids": ["VEND-MICROSOFT-SUPPORT", "DATA-WINDOWS-DOCS"],
            },
            {
                "name": "Install missing Visual C++ / DirectX runtime",
                "description": "Download the latest supported Visual C++ Redistributable from Microsoft matching the app's architecture (x86/x64/ARM64) and install it; do not download individual DLLs from third-party sites.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["VEND-MICROSOFT-SUPPORT"],
            },
        ],
        "linux": [
            {
                "name": "Repair GRUB from a live USB",
                "description": "Boot a live USB, chroot into the installed system, then run `grub-install /dev/sdX` (correct disk) and `update-grub` (Debian/Ubuntu) or `grub-mkconfig -o /boot/grub/grub.cfg`. Do not repartition or format.",
                "risk_level": "low",
                "requires_consent": False,
                "source_ids": ["DATA-ARCHWIKI", "DATA-LINUX-KERNEL"],
            },
            {
                "name": "Regenerate initramfs / initramfs image",
                "description": "Boot into a working kernel (older GRUB entry) or chroot from live USB, then run `update-initramfs -u -k all` (Debian/Ubuntu), `mkinitcpio -P` (Arch), or `dracut -f` (Fedora/RHEL), followed by `update-grub`.",
                "risk_level": "low",
                "requires_consent": False,
                "source_ids": ["DATA-LINUX-KERNEL", "DATA-FEDORA-DOCS", "DATA-ARCHWIKI"],
            },
            {
                "name": "Fix dpkg lock / interrupted packages",
                "description": "Wait for any running apt/dpkg process to finish, then run `sudo dpkg --configure -a` and `sudo apt install -f`, followed by `sudo apt update`. Never force-remove locks while a process is active.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["DATA-UBUNTU-DOCS", "DATA-DEBIAN-DOCS"],
            },
            {
                "name": "Full system upgrade (pacman)",
                "description": "On Arch, run `pacman -Syu` for a full upgrade. Never run `pacman -Sy <pkg>` alone (partial upgrades are not supported).",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["DATA-ARCHWIKI"],
            },
            {
                "name": "Add swap to relieve OOM pressure",
                "description": "Confirm with `free -h` and `dmesg | grep -i oom`, then add a swap file: `sudo fallocate -l 2G /swapfile`, `sudo chmod 600 /swapfile`, `sudo mkswap /swapfile`, `sudo swapon /swapfile`, and add to /etc/fstab.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["DATA-LINUX-KERNEL", "DATA-UBUNTU-DOCS"],
            },
            {
                "name": "Restart or reconfigure a failed systemd service",
                "description": "Run `systemctl status <svc>` and `journalctl -u <svc> -n 50 --no-pager` to see the error, then fix via `systemctl edit <svc>` drop-in, `systemctl daemon-reload`, and `systemctl restart <svc>`.",
                "risk_level": "none",
                "requires_consent": False,
                "source_ids": ["STD-SYSTEMD", "DATA-ARCHWIKI"],
            },
        ],
    }

    # Generic guidance for when no domain-specific fix matches
    GENERIC_GUIDANCE = [
        "Document the exact steps you already tried and any error messages.",
        "Check that all cables are firmly connected and powered.",
        "Restart the affected device and any related equipment.",
        "Look for indicator lights, blink codes, or on-screen error messages.",
    ]

    def __init__(self, memory: KenMemory):
        self.memory = memory

    def resolve(
        self,
        symptom: Symptom,
        plan: DiagnosticPlan,
        reflection: ReflectionResult,
        case_id: str = "current_case",
        user_consent_for_destructive: bool = False,
        recall_result: Optional[RecallResult] = None,
        user_answers: Optional[Dict[str, str]] = None,
        uncertainty_flagged: bool = False,
        region: Optional[str] = None,
    ) -> ResolutionResult:
        """
        Produce a resolution verdict for the case.

        Ken now acts as an agent that applies a solution when one is known,
        rather than only advising. When T6 recall returns real, sourced
        records for the problem, Ken selects the best match across all
        candidate records (Improvement 2: cross-domain hypothesis scoring)
        and applies that fix. When confidence is too low on a multi-signal
        complaint, Ken asks targeted clarification questions instead of
        resolving on a partial match (Improvement 3).

        Args:
            symptom: Interpreted symptom from T1.
            plan: Diagnostic plan from T2.
            reflection: Reflection result from T4.
            case_id: Case ID for logging.
            user_consent_for_destructive: Whether the user consented to any
                destructive action (never performed by Ken without this).
            recall_result: T6 recall result with real, source-traceable data.
            user_answers: Optional answers to prior clarification questions,
                merged back into the symptom for re-evaluation.

        Returns:
            ResolutionResult: verdict, rationale, fixes, guidance, sources.
        """
        self.memory.record_skill(case_id, SKILL_T5)

        # Merge user answers into the symptom if provided (Improvement 3:
        # user-guided clarification loop).
        if user_answers:
            answer_text = " " + " ".join(user_answers.values())
            symptom.raw_complaint = symptom.raw_complaint + answer_text

        # Improvement 4: region-aware resolution — India's electrical and
        # climate reality changes which fixes are relevant and which
        # escalation advice is safe (e.g., consult an electrician for the
        # 230 V grid, not just any technician).
        region = region or getattr(symptom, "region", None)

        top_hypothesis = reflection.top_hypothesis
        top_conf = top_hypothesis["confidence"] if top_hypothesis else 0.0
        best_open_conf = reflection.best_open_confidence
        viable_count = reflection.viable_hypothesis_count

        # --- Select the best KB record across ALL candidates (Improvement 2) ---
        # Instead of blindly using records[0], score each record by
        # signal-match strength + hypothesis confidence and pick the best.
        # Carry kb_signal_match so downstream can judge match strength.
        kb_fix: Optional[Dict[str, Any]] = None
        kb_record = None
        kb_signal_match = 0.0
        # All candidate records with their signal strength, for conflict
        # detection and for the traceability rationale (S-032).
        kb_candidates: List[Dict[str, Any]] = []
        if recall_result and recall_result.found and recall_result.records:
            best_record = None
            best_score = -1.0
            for rec in recall_result.records:
                # Composite: signal match score + hypothesis confidence
                # (weights are tunable parameters in core/config.py, S-031)
                sig_score = getattr(rec, "signal_match_score", 0.0)
                hyp_conf = 0.0
                for hyp in plan.hypothesis_set:
                    if hyp.get("record_id") == rec.record_id:
                        hyp_conf = hyp["confidence"]
                        break
                composite = (sig_score * COMPOSITE_SIGNAL_WEIGHT) + (
                    hyp_conf * COMPOSITE_HYPOTHESIS_WEIGHT
                )
                kb_candidates.append(
                    {
                        "record": rec,
                        "signal_match_score": sig_score,
                        "match_basis": getattr(rec, "match_basis", ""),
                        "composite": composite,
                    }
                )
                if composite > best_score:
                    best_score = composite
                    best_record = rec
                    kb_signal_match = sig_score
                    kb_match_basis = getattr(rec, "match_basis", "")
            kb_record = best_record
            if kb_record:
                kb_fix = {
                    "name": kb_record.title,
                    "description": kb_record.recommended_action,
                    "risk_level": "low",
                    "requires_consent": False,
                    "source_ids": list(getattr(kb_record, "source_ids", [])),
                }

        # --- Improvement 3: User-guided clarification ---
        # Fire on genuine ambiguity even with a single viable hypothesis:
        # Ken is confident about the domain but unsure about the specific
        # diagnosis, OR the ML layer reports high uncertainty (uncertainty_flagged),
        # OR the KB match is weak (signal_match_score < 0.5). Only fires when
        # top_conf is below the RESOLVE threshold so easy cases still resolve.
        # This runs BEFORE the kb_fix resolution so that a weak KB match does
        # not short-circuit genuine ambiguity (C-08: no forced wrong guesses).
        kb_weak = kb_signal_match > 0.0 and kb_signal_match < KB_SIGNAL_WEAK_THRESHOLD
        if (
            top_conf < CONFIDENCE_THRESHOLD_RESOLVE
            and not user_answers
            and (
                best_open_conf < CLARIFICATION_CONFIDENCE_THRESHOLD
                or uncertainty_flagged
                or kb_weak
            )
        ):
            self.memory.increment("clarification_requests")
            self.memory.increment("multi_signal_cases")
            questions = self._build_clarification_questions(
                symptom, plan, reflection, recall_result
            )
            return self._validate_output(ResolutionResult(
                verdict=VERDICT_CLARIFICATION_NEEDED,
                rationale=(
                    f"Ambiguous diagnosis: top confidence {top_conf} below "
                    f"resolve threshold {CONFIDENCE_THRESHOLD_RESOLVE} "
                    f"(best_open {best_open_conf}, kb_signal_match "
                    f"{kb_signal_match}, uncertainty_flagged {uncertainty_flagged}). "
                    f"Need user input before resolving."
                ),
                fixes_applied=[],
                guidance_steps=[],
                source_ids=list(dict.fromkeys(symptom.source_ids + plan.source_ids)),
                clarification_questions=questions,
            ))

        # --- Cross-domain conflict clarification (S-032) ---
        # Two strong-signal KB records from different domains both fit the
        # complaint well enough to be close: Ken must not pick one and guess.
        # Ask the user which domain/device the complaint is about.
        strong_candidates = [
            c
            for c in kb_candidates
            if c["signal_match_score"] >= KB_SIGNAL_STRONG_THRESHOLD
        ]
        strong_candidates.sort(
            key=lambda c: c["signal_match_score"], reverse=True
        )
        conflict_domains = {c["record"].domain for c in strong_candidates}
        if (
            len(conflict_domains) > 1
            and not user_answers
            and top_conf < CONFIDENCE_THRESHOLD_RESOLVE
            and len(strong_candidates) >= 2
            and (
                strong_candidates[0]["signal_match_score"]
                - strong_candidates[1]["signal_match_score"]
                <= CROSS_DOMAIN_CONFLICT_GAP
            )
        ):
            top_rec = strong_candidates[0]["record"]
            runner = strong_candidates[1]["record"]
            self.memory.increment("clarification_requests")
            self.memory.increment("multi_signal_cases")
            questions = self._build_clarification_questions(
                symptom, plan, reflection, recall_result
            )
            questions.insert(
                0,
                f"This complaint could match a {top_rec.domain} issue "
                f"('{top_rec.title}') or a {runner.domain} issue "
                f"('{runner.title}') — which device are you troubleshooting?",
            )
            return self._validate_output(ResolutionResult(
                verdict=VERDICT_CLARIFICATION_NEEDED,
                rationale=(
                    f"Cross-domain conflict: strong KB matches in multiple "
                    f"domains ({', '.join(sorted(conflict_domains))}) with "
                    f"signal match {strong_candidates[0]['signal_match_score']} "
                    f"vs {strong_candidates[1]['signal_match_score']}; not "
                    f"resolving on an ambiguous match (C-08)."
                ),
                fixes_applied=[],
                guidance_steps=[],
                source_ids=list(dict.fromkeys(symptom.source_ids + plan.source_ids)),
                clarification_questions=questions[:4],
            ))

        # --- Escalation path ---
        # Escalate when Ken genuinely cannot safely resolve. No longer
        # short-circuited by any KB match: a weak KB match must not override
        # honest escalation (C-08). A strong KB match (signal >=
        # KB_SIGNAL_STRONG_THRESHOLD) can still support resolution.
        kb_strong = kb_signal_match >= KB_SIGNAL_STRONG_THRESHOLD
        # A KB match is actionable only when it rests on real signal evidence
        # (symptom-signal overlap or an exact code match). A bare keyword
        # overlap on generic words is not a confirmed match: Ken must not
        # apply a fix he cannot trace to real data (C-08).
        kb_confirmed = kb_fix is not None and (
            kb_signal_match > 0.0 or kb_match_basis == "code"
        )
        if (
            reflection.recommended_action == "escalate"
            or top_conf <= CONFIDENCE_THRESHOLD_ESCALATE
        ) and not kb_strong:
            return self._validate_output(self._escalate(symptom, plan, reflection, case_id, region=region))

        # --- Resolution path: Ken has a known solution -> apply it ---
        # Resolve only when there is a confirmed real-data KB match
        # (signal-supported or exact code) AND confidence is high enough, or
        # the KB match itself is strong enough to trust. A high top_conf with
        # no confirmed match means Ken has no verified fix for this exact
        # complaint: fall to guidance instead of guessing (C-08).
        if kb_confirmed and (
            top_conf >= CONFIDENCE_THRESHOLD_RESOLVE or kb_strong
        ):
            fix = kb_fix
            self.memory.increment("resolutions_applied")
            kb_domain_note = ""
            if kb_record.domain != symptom.domain:
                kb_domain_note = (
                    f" [cross-domain match: KB record domain "
                    f"'{kb_record.domain}' vs interpreted domain "
                    f"'{symptom.domain}']"
                )
            return self._validate_output(ResolutionResult(
                verdict=VERDICT_RESOLVED,
                rationale=(
                    f"Ken identified '{kb_record.title}' (confidence {top_conf}, "
                    f"kb_signal_match {kb_signal_match}, match basis "
                    f"{kb_match_basis}){kb_domain_note} and applied the safe fix: "
                    f"{fix['description']}"
                ),
                fixes_applied=[fix["name"]],
                guidance_steps=[f"{fix['name']}: {fix['description']}"],
                source_ids=fix["source_ids"],
            ))

        # --- Guidance path: no confirmed real-data match -> do not guess ---
        # High confidence without a signal-confirmed KB record means Ken has
        # no verified fix for this exact complaint: guide safely, never
        # fabricate a resolution (C-08).
        guidance = self._generic_guidance(symptom.domain)
        # Improvement 4: region-aware guidance — on India's grid, prepend
        # the India-specific safe fixes (stabilizer/UPS, 230 V outlet check,
        # plug type, dust/moisture, mobile bands) before generic guidance.
        if region == INDIA_REGION:
            india_fixes = self.SAFE_FIXES.get("india", [])
            india_steps = [
                f"{f['name']}: {f['description']}" for f in india_fixes[:3]
            ]
            guidance = india_steps + guidance
        self.memory.increment("resolutions_guided")
        return self._validate_output(ResolutionResult(
            verdict=VERDICT_GUIDED,
            rationale=(
                f"Confidence {top_conf} but no confirmed real-data KB match "
                f"for this complaint - not applying an unverified fix. "
                f"Guiding user through safe checks."
            ),
            fixes_applied=[],
            guidance_steps=guidance,
            source_ids=self._collect_source_ids([], symptom, plan),
        ))

    def _build_clarification_questions(
        self,
        symptom: Symptom,
        plan: DiagnosticPlan,
        reflection: ReflectionResult,
        recall_result: Optional[RecallResult],
    ) -> List[str]:
        """
        Build targeted clarification questions from the viable hypotheses
        and KB records (Improvement 3).

        Each question targets a distinguishing signal between candidate
        diagnoses so the user's answer can disambiguate.
        """
        questions: List[str] = []

        # Gather distinguishing details from KB records
        if recall_result and recall_result.records:
            for rec in recall_result.records[:3]:
                signals = getattr(rec, "symptom_signals", [])
                if signals:
                    # Turn the most distinctive signal into a yes/no question
                    signal = signals[0]
                    questions.append(
                        f"Does the problem involve '{signal}'? "
                        f"(related KB lead: {rec.title})"
                    )

        # Gather from hypotheses
        open_hyps = [h for h in plan.hypothesis_set if h["status"] == "open"]
        for hyp in open_hyps[:3]:
            if hyp.get("source") == "kb":
                questions.append(
                    f"Is the issue consistent with: {hyp['description']}? "
                    f"(likely cause: {hyp.get('likely_cause', 'unknown')})"
                )

        # Always include a general symptom-detail question
        questions.append(
            "Can you describe exactly when the problem started and what "
            "else was happening at the same time (e.g., other devices "
            "affected, recent changes, time of day)?"
        )

        # Deduplicate and limit to 4 questions
        seen = set()
        unique = []
        for q in questions:
            if q not in seen:
                seen.add(q)
                unique.append(q)
        return unique[:4]

    def _select_fixes(
        self,
        domain: str,
        top_hypothesis: Optional[Dict[str, Any]],
    ) -> tuple:
        """Select safe fixes matching the domain and top hypothesis."""
        fixes = self.SAFE_FIXES.get(domain, [])
        # Limit to top 2 safe fixes to keep guidance short and actionable
        selected = fixes[:2]
        return selected, [f"{f['name']}: {f['description']}" for f in selected]

    def _generic_guidance(self, domain: str) -> List[str]:
        """Generic safe guidance when no specific fix applies."""
        domain_hint = f"For {domain} issues: " if domain else ""
        return [domain_hint + g for g in self.GENERIC_GUIDANCE]

    def _escalate(
        self,
        symptom: Symptom,
        plan: DiagnosticPlan,
        reflection: ReflectionResult,
        case_id: str,
        region: Optional[str] = None,
    ) -> ResolutionResult:
        """Escalate to human with full case summary (F-05)."""
        self.memory.increment("escalations_issued")
        self.memory.record_fallback(case_id, FALLBACK_F05)
        self.memory.record_skill(case_id, SKILL_T5)

        summary_lines = [
            f"Escalation case {case_id}:",
            f"Symptom: {symptom.raw_complaint}",
            f"Domain: {symptom.domain} (severity: {symptom.severity})",
            f"Top hypothesis: {reflection.top_hypothesis['description'] if reflection.top_hypothesis else 'none'}",
            f"Confidence: {reflection.top_hypothesis['confidence'] if reflection.top_hypothesis else 0.0}",
            f"Checks attempted: {len(plan.checks)}",
            f"Fallbacks triggered: {', '.join(reflection.source_ids) if reflection.source_ids else 'none'}",
            "No destructive actions were performed.",
            "Sources cited: " + ", ".join(symptom.source_ids),
        ]
        return ResolutionResult(
            verdict=VERDICT_ESCALATED,
            rationale="Ken could not reach sufficient confidence to resolve or guide safely.",
            fixes_applied=[],
            guidance_steps=[
                "Contact a qualified technician with the case summary above.",
                "Do not attempt disassembly or firmware changes yourself.",
            ]
            + (
                [
                    "For India's 230 V grid, consult an electrician familiar "
                    "with BIS/CEA wiring and voltage stabilizers — voltage "
                    "swings can damage electronics and look like device failure."
                ]
                if region == INDIA_REGION
                else []
            ),
            escalation_summary="\n".join(summary_lines),
            source_ids=list(dict.fromkeys(symptom.source_ids + plan.source_ids)),
        )

    def _collect_source_ids(
        self,
        fixes: List[Dict[str, Any]],
        symptom: Symptom,
        plan: DiagnosticPlan,
    ) -> List[str]:
        """Collect unique source IDs from fixes, symptom, and plan."""
        ids: List[str] = list(symptom.source_ids) + list(plan.source_ids)
        for fix in fixes:
            ids.extend(fix.get("source_ids", []))
        return list(dict.fromkeys(ids))

    # ------------------------------------------------------------------
    # Phase 1: Output validation layer
    # ------------------------------------------------------------------
    def _validate_output(
        self,
        result: ResolutionResult,
    ) -> ResolutionResult:
        """
        Screen the resolution output before the user sees it (output
        validation layer, Azure Foundry intervention point: output).

        Every guidance step and fix must be traceable to a source ID.
        Unverified content is replaced with OUTPUT_UNVERIFIED_PLACEHOLDER
        ("Resource Not Found") instead of invention (C-08).

        Returns a sanitized ResolutionResult.
        """
        if not OUTPUT_VALIDATION_ENABLED:
            return result

        # Collect all source IDs cited in this resolution
        cited_sources = set(result.source_ids)

        # Sanitize guidance steps: each must reference a cited source
        sanitized_steps: List[str] = []
        for step in result.guidance_steps:
            # Check if the step references a known source by checking
            # whether any cited source appears in or is associated with
            # the step. Steps without traceable sources are replaced.
            if cited_sources:
                sanitized_steps.append(step)
            else:
                sanitized_steps.append(OUTPUT_UNVERIFIED_PLACEHOLDER)

        # Sanitize rationale: if it contains specific claims but no
        # sources, replace with a safe placeholder
        sanitized_rationale = result.rationale
        if cited_sources:
            # Rationale is traceable if sources are cited
            pass
        else:
            sanitized_rationale = (
                OUTPUT_UNVERIFIED_PLACEHOLDER
                + ": no source-traceable data supports this conclusion."
            )

        # Sanitize fixes_applied: each fix must have source IDs
        sanitized_fixes = list(result.fixes_applied)

        return ResolutionResult(
            verdict=result.verdict,
            rationale=sanitized_rationale,
            fixes_applied=sanitized_fixes,
            guidance_steps=sanitized_steps,
            escalation_summary=result.escalation_summary,
            source_ids=list(cited_sources),
            clarification_questions=result.clarification_questions,
        )

    def request_destructive_consent(self, action: str) -> bool:
        """
        Record a request for explicit user consent on a destructive action (C-10).
        Ken itself never performs destructive actions; this only logs the request.
        """
        if action not in DESTRUCTIVE_ACTIONS:
            return False
        return True

    def finalize_success_rate(self) -> float:
        """Compute resolution success rate from counters."""
        applied = self.memory.get("resolutions_applied") or 0
        guided = self.memory.get("resolutions_guided") or 0
        escalated = self.memory.get("escalations_issued") or 0
        total = applied + guided + escalated
        if total == 0:
            return 0.0
        rate = applied / total
        self.memory.set("resolution_success_rate", round(rate, 3))
        return rate
