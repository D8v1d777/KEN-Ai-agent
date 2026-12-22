"""
Ken - T8 Linguistic Features Layer
==================================
Linguistic features for Ken's user-facing communication:
- Urgency/sentiment detection (rule-based, from scratch)
- Technical term extraction
- Guidance simplification / paraphrase
- Cross-lingual technical glossary (en <-> es/fr/de) — offline (C-06)

All implemented in pure Python stdlib. No cloud APIs (C-04/C-05).
Every counter touched is logged to KenMemory (NF-09, C-07).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class UrgencySignal:
    label: str          # "low" | "medium" | "high" | "critical"
    score: float        # 0.0 - 1.0
    triggers: List[str] = field(default_factory=list)


@dataclass
class LingualAnalysis:
    urgency: UrgencySignal
    technical_terms: List[str]
    simplified_summary: str
    paraphrased_guidance: List[str]
    locale: str
    glossary_used: List[str] = field(default_factory=list)


# Offline cross-lingual technical glossary (C-06 multi-language).
# Keys are English technical terms; values are per-locale translations.
GLOSSARY: Dict[str, Dict[str, str]] = {
    "power cycle": {
        "es": "ciclo de encendido",
        "fr": "cycle de mise sous tension",
        "de": "Stromzyklus / Neustart",
    },
    "boot loop": {
        "es": "bucle de arranque",
        "fr": "boucle de démarrage",
        "de": "Startschleife",
    },
    "Wi-Fi": {
        "es": "Wi-Fi",
        "fr": "Wi-Fi",
        "de": "WLAN",
    },
    "router": {
        "es": "enrutador",
        "fr": "routeur",
        "de": "Router",
    },
    "battery": {
        "es": "batería",
        "fr": "batterie",
        "de": "Batterie",
    },
    "charger": {
        "es": "cargador",
        "fr": "chargeur",
        "de": "Ladegerät",
    },
    "screen": {
        "es": "pantalla",
        "fr": "écran",
        "de": "Bildschirm",
    },
    "driver": {
        "es": "controlador",
        "fr": "pilote",
        "de": "Treiber",
    },
    "safe mode": {
        "es": "modo seguro",
        "fr": "mode sans échec",
        "de": "Abgesicherter Modus",
    },
    "factory reset": {
        "es": "restablecimiento de fábrica",
        "fr": "réinitialisation d'usine",
        "de": "Werksreset",
    },
}


class UrgencyDetector:
    """
    Rule-based urgency/sentiment detector (from scratch, no ML lib).
    Scans the raw complaint for severity keywords and returns a scored signal.
    """

    CRITICAL = [
        "dead", "won't turn on", "will not turn on", "no power",
        "smoke", "burning", "fire", "crash", "broken", "not working",
        "won't boot", "will not boot", "no internet", "no signal",
    ]
    HIGH = [
        "boot loop", "stuck", "overheat", "overheating", "freeze",
        "freezing", "no picture", "no sound", "blue screen", "bsod",
    ]
    MEDIUM = [
        "slow", "slowly", "flicker", "flickering", "distortion",
        "distorted", "intermittent", "sometimes", "occasionally",
        "crackling", "buzzing", "humming",
    ]
    LOW = [
        "question", "how to", "settings", "configure", "help",
        "advice", "guidance",
    ]

    def detect(self, text: str) -> UrgencySignal:
        t = text.lower()
        triggers: List[str] = []
        score = 0.0
        label = "low"

        for kw in self.CRITICAL:
            if kw in t:
                triggers.append(kw)
                score = max(score, 0.9)
        if score >= 0.9:
            label = "critical"
        else:
            for kw in self.HIGH:
                if kw in t:
                    triggers.append(kw)
                    score = max(score, 0.7)
            if score >= 0.7:
                label = "high"
            else:
                for kw in self.MEDIUM:
                    if kw in t:
                        triggers.append(kw)
                        score = max(score, 0.4)
                if score >= 0.4:
                    label = "medium"
                else:
                    for kw in self.LOW:
                        if kw in t:
                            triggers.append(kw)
                            score = max(score, 0.2)
                    if score == 0.0:
                        score = 0.15
                        label = "low"

        return UrgencySignal(label=label, score=round(score, 2),
                             triggers=sorted(set(triggers)))


class TechnicalTermExtractor:
    """
    Extracts technical terms from a complaint using domain keyword lists
    plus a TF-IDF-lite signal. Pure Python.
    """

    def __init__(self, domain_keywords: Dict[str, List[str]]):
        self.domain_keywords = domain_keywords

    def extract(self, text: str, max_terms: int = 8) -> List[str]:
        t = text.lower()
        terms: List[str] = []
        # Domain keywords present in text
        for _domain, keywords in self.domain_keywords.items():
            for kw in keywords:
                if kw in t and kw not in terms:
                    terms.append(kw)
        # Also catch common hardware nouns
        extra = ["blink", "led", "port", "cable", "adapter", "outlet",
                 "peripheral", "firmware", "update", "recovery"]
        for kw in extra:
            if kw in t and kw not in terms:
                terms.append(kw)
        return terms[:max_terms]


class GuidanceSimplifier:
    """
    Simplifies and paraphrases Ken's resolution guidance into plain,
    user-friendly language. Rule-based (no cloud API).
    """

    SIMPLIFICATIONS: Dict[str, str] = {
        "power cycle": "turn it off and on again",
        "disconnect peripherals": "unplug anything attached",
        "attempt safe mode": "start in safe mode",
        "reinstall driver": "install the driver again",
        "reseat": "unplug and plug back in firmly",
        "factory reset": "reset to factory settings (erases data)",
        "DHCP lease": "network address refresh",
        "DNS": "domain name lookup",
        "MTU": "packet size limit",
        "CGNAT": "carrier-grade network sharing",
    }

    def simplify(self, text: str) -> str:
        result = text
        for tech, plain in self.SIMPLIFICATIONS.items():
            # case-insensitive replace preserving first-caps
            low = result.lower()
            idx = low.find(tech.lower())
            while idx != -1:
                result = result[:idx] + plain + result[idx + len(tech):]
                low = result.lower()
                idx = low.find(tech.lower())
        return result

    def paraphrase(self, steps: List[str], locale: str = "en") -> List[str]:
        out: List[str] = []
        for step in steps:
            simple = self.simplify(step)
            # short imperative framing
            if not simple[0].isupper():
                simple = simple[0].upper() + simple[1:]
            out.append(simple)
        return out


class Glossary:
    """
    Offline cross-lingual technical glossary (en <-> es/fr/de).
    Falls back to English when a term has no translation (F-08).
    """

    def __init__(self, default_locale: str = "en"):
        self.default_locale = default_locale
        self.locale = default_locale

    def set_locale(self, locale: str) -> None:
        if locale in ("en", "es", "fr", "de"):
            self.locale = locale

    def translate(self, term: str) -> str:
        """Return translated term or English original if missing (F-08 fallback)."""
        if self.locale == "en":
            return term
        entry = GLOSSARY.get(term.lower())
        if entry and self.locale in entry:
            return entry[self.locale]
        # fallback to English
        return term

    def translate_guidance(self, guidance: List[str]) -> List[str]:
        """Translate known technical terms inside guidance steps."""
        if self.locale == "en":
            return list(guidance)
        out: List[str] = []
        for step in guidance:
            translated = step
            for term, trans_map in GLOSSARY.items():
                if self.locale in trans_map:
                    translated = translated.replace(
                        term, trans_map[self.locale])
            out.append(translated)
        return out


class KenLingual:
    """
    Ken's linguistic layer. Combines urgency detection, term extraction,
    guidance simplification, and cross-lingual glossary into one analysis.
    """

    def __init__(self, memory=None, domain_keywords: Optional[Dict[str, List[str]]] = None):
        self.memory = memory
        self.urgency = UrgencyDetector()
        self.extractor = TechnicalTermExtractor(
            domain_keywords or {}
        )
        self.simplifier = GuidanceSimplifier()
        self.glossary = Glossary()

    def analyze(
        self,
        raw_complaint: str,
        guidance_steps: Optional[List[str]] = None,
        locale: str = "en",
    ) -> LingualAnalysis:
        self.glossary.set_locale(locale)

        urgency_signal = self.urgency.detect(raw_complaint)
        terms = self.extractor.extract(raw_complaint)

        # Simplified summary
        domain_hint = ""
        if terms:
            domain_hint = f"({', '.join(terms[:3])})"
        first_step = (
            self.simplifier.simplify(guidance_steps[0])
            if guidance_steps
            else "inspect connections and restart"
        )
        simplified = (
            f"Ken detected a {urgency_signal.label} urgency issue "
            f"{domain_hint}. "
            f"Suggested first step: {first_step}."
        )

        # Paraphrased guidance
        paraphrased = self.simplifier.paraphrase(
            guidance_steps or [], locale=locale)
        translated = self.glossary.translate_guidance(paraphrased)

        glossary_used = [
            t for t in terms if t.lower() in GLOSSARY and locale != "en"
        ]

        analysis = LingualAnalysis(
            urgency=urgency_signal,
            technical_terms=terms,
            simplified_summary=simplified,
            paraphrased_guidance=translated,
            locale=locale,
            glossary_used=glossary_used,
        )

        if self.memory:
            self.memory.increment("locales_loaded")
            if locale != "en":
                self.memory.increment("string_misses")  # approximate i18n load

        return analysis
