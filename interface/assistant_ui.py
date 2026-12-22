"""
Ken - Google Assistant–Style Interface (Multilingual)
=====================================================
Conversational CLI UI modeled on Google Assistant:
- Welcome card with language indicator
- Multi-language support (en / es / fr / de) via L1 bundles
- Mid-conversation language switching (`/lang es`)
- Conversation history (`/history`)
- Clean bordered output, verdict chips, fix/guidance lists
- Offline-first, no auth, voice ready (V1/V2 toggle placeholder)

Usage:
    python interface/assistant_ui.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from core.agent import KenAgent
from storage.memory import KenMemory
from skills.l1_i18n import L1MultiLanguage, STRINGS, SUPPORTED_LOCALES


# Non-translatable chrome (kept in English for command parsing)
COMMANDS = {
    "quit": ("quit", "exit", "bye"),
    "lang": ("/lang", "/language"),
    "history": ("/history", "/hist"),
    "help": ("/help", "/?"),
}


def _box(title: str, lines: list, width: int = 60) -> str:
    out = [f"┌{'─' * (width - 2)}┐"]
    out.append(f"│ {title:<{width - 4}} │")
    out.append(f"├{'─' * (width - 2)}┤")
    for line in lines:
        # wrap long lines
        while len(line) > width - 4:
            out.append(f"│ {line[:width - 4]}│")
            line = line[width - 4:]
        out.append(f"│ {line:<{width - 4}} │")
    out.append(f"└{'─' * (width - 2)}┘")
    return "\n".join(out)


def _welcome(ui: L1MultiLanguage) -> str:
    lines = [
        ui.t("app.name") + " — " + ui.t("app.tagline"),
        "Built from scratch  |  Offline-first  |  No auth  |  Free",
        f"Language: {ui.locale.upper()}  (try: /lang es, /lang fr, /lang de)",
        f"{ui.t('prompt')}",
    ]
    return _box("👋  Hello! I'm Ken", lines)


def _format_result(result: dict, ui: L1MultiLanguage, width: int = 60) -> str:
    lines = []
    lines.append(f"┌─ Case: {result['case_id']}")
    lines.append(
        f"│ Domain: {result['symptom']['domain']}  "
        f"Severity: {result['symptom']['severity']}  "
        f"Confidence: {result['symptom']['confidence']}"
    )
    lines.append("├─ Verdict: " + result["verdict"].upper())
    lines.append(f"│ {ui.t('reason.prefix')} {result['rationale']}")

    if result["fixes"]:
        lines.append(f"│ {ui.t('fix.prefix')}")
        for i, fix in enumerate(result["fixes"], 1):
            lines.append(f"│   {i}. {fix}")

    if result["guidance"]:
        lines.append(f"│ {ui.t('guidance.prefix')}")
        for i, step in enumerate(result["guidance"], 1):
            lines.append(f"│   {i}. {step}")

    if result["recall"]["found"]:
        lines.append(f"│ {ui.t('recall.found')}")
        for rec in result["recall"]["records"]:
            lines.append(f"│   • {rec['title']} ({rec['code']})")
            lines.append(f"│     {ui.t('recall.cause')} {rec['likely_cause']}")
            lines.append(f"│     {ui.t('recall.action')} {rec['recommended_action']}")
            lines.append(f"│     {ui.t('recall.sources')} {', '.join(rec['source_ids'])}")

    if result["probe_results"]:
        lines.append("│ Checks performed:")
        for p in result["probe_results"]:
            status = "✓" if p["success"] else "✗"
            lines.append(f"│   {status} {p['probe']}")

    lines.append(
        f"│ {ui.t('turn.time')}: {result['turn_duration_ms']} ms  "
        f"{ui.t('traceability')}: {result['traceability_rate']*100:.0f}%"
    )
    lines.append("└─")
    return "\n".join(lines)


def run() -> int:
    memory = KenMemory()
    agent = KenAgent(memory)
    ui = L1MultiLanguage(memory)

    print(_welcome(ui))
    print()
    history: list = []

    while True:
        try:
            prompt_text = f"{ui.t('prompt')} "
            complaint = input(prompt_text).strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n{ui.t('goodbye')}")
            break

        if not complaint:
            continue

        # Command handling (always English commands)
        low = complaint.lower()
        if low in COMMANDS["quit"]:
            print(f"{ui.t('goodbye')}")
            break

        if low in COMMANDS["help"]:
            print(
                _box(
                    "Commands",
                    [
                        "/lang <en|es|fr|de>  — switch language",
                        "/history            — show conversation history",
                        "/quit               — exit Ken",
                        "Describe a technical problem to diagnose it.",
                    ],
                )
            )
            continue

        if low.startswith(COMMANDS["lang"][0]) or low.startswith(COMMANDS["lang"][1]):
            parts = complaint.split()
            if len(parts) >= 2:
                target = parts[1]
                if ui.set_locale(target):
                    print(_welcome(ui))
                    print()
                else:
                    print(
                        f"Unsupported language: {target}. "
                        f"Available: {', '.join(SUPPORTED_LOCALES)}"
                    )
            else:
                print(f"Current language: {ui.locale}. "
                      f"Usage: /lang en|es|fr|de")
            continue

        if low in COMMANDS["history"]:
            if not history:
                print("No conversation history yet.")
            else:
                print(_box("Conversation history", history[-10:]))
            continue

        # Out-of-scope guard (C-02)
        non_technical = any(
            kw in low for kw in ("joke", "poem", "story", "recipe",
                                 "medical", "legal", "financial",
                                 "love", "marry", "weather")
        )
        if non_technical:
            print(ui.t("scope.refusal"))
            print()
            continue

        # Diagnose
        result = agent.diagnose(complaint)
        rendered = _format_result(result, ui)
        print(rendered)
        print()

        # Persist counters (FR-11)
        memory.save()

        # Append to history (short form)
        history.append(
            f"You: {complaint[:50]} → {result['verdict'].upper()} "
            f"({result['symptom']['domain']})"
        )

    return 0


if __name__ == "__main__":
    sys.exit(run())
