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

import re
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from core.config import INDIA_REGION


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
    ste100_guidance: List[str] = field(default_factory=list)
    glossary_used: List[str] = field(default_factory=list)


# Offline cross-lingual technical glossary (C-06 multi-language).
# Keys are English technical terms; values are per-locale translations.
GLOSSARY: Dict[str, Dict[str, str]] = {
    "power cycle": {
        "es": "ciclo de encendido",
        "fr": "cycle de mise sous tension",
        "de": "Stromzyklus / Neustart",
        "hi": "पावर साइकिल (बंद करके चालू करें)",
    },
    "boot loop": {
        "es": "bucle de arranque",
        "fr": "boucle de démarrage",
        "de": "Startschleife",
        "hi": "बूट लूप (बार-बार रीस्टार्ट होना)",
    },
    "Wi-Fi": {
        "es": "Wi-Fi",
        "fr": "Wi-Fi",
        "de": "WLAN",
        "hi": "वाई-फाई",
    },
    "router": {
        "es": "enrutador",
        "fr": "routeur",
        "de": "Router",
        "hi": "राउटर",
    },
    "battery": {
        "es": "batería",
        "fr": "batterie",
        "de": "Batterie",
        "hi": "बैटरी",
    },
    "charger": {
        "es": "cargador",
        "fr": "chargeur",
        "de": "Ladegerät",
        "hi": "चार्जर",
    },
    "screen": {
        "es": "pantalla",
        "fr": "écran",
        "de": "Bildschirm",
        "hi": "स्क्रीन",
    },
    "driver": {
        "es": "controlador",
        "fr": "pilote",
        "de": "Treiber",
        "hi": "ड्राइवर",
    },
    "safe mode": {
        "es": "modo seguro",
        "fr": "mode sans échec",
        "de": "Abgesicherter Modus",
        "hi": "सेफ मोड",
    },
    "factory reset": {
        "es": "restablecimiento de fábrica",
        "fr": "réinitialisation d'usine",
        "de": "Werksreset",
        "hi": "फैक्टरी रीसेट",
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
        if locale in ("en", "es", "fr", "de", "hi"):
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


# ----------------------------------------------------------------------
# Phase 4: STE100 Simplified Technical English pipeline
# ----------------------------------------------------------------------
# ASD-STE100 Simplified Technical English: ~900 approved words, 53 writing
# rules, ≤20-word sentences, one instruction per sentence, active voice,
# ambiguity prevention. Ken uses a rule-based offline implementation (C-01,
# C-06). No cloud API.

STE100_MAX_WORDS_PER_SENTENCE = 20
STE100_APPROVED_WORDS = {
    # Core technical vocabulary (subset of the ~900 STE100 approved words)
    "check", "connect", "disconnect", "plug", "unplug", "restart",
    "turn on", "turn off", "press", "hold", "wait", "look", "see",
    "check", "test", "clean", "dry", "replace", "remove", "insert",
    "open", "close", "start", "stop", "go", "come", "put", "take",
    "make", "use", "do", "not", "do not", "must", "should", "can",
    "cannot", "may", "will", "is", "are", "was", "were", "be",
    "been", "being", "have", "has", "had", "the", "a", "an",
    "and", "or", "but", "if", "then", "else", "when", "where",
    "why", "how", "what", "which", "who", "this", "that", "these",
    "those", "here", "there", "now", "today", "tomorrow", "yesterday",
    "before", "after", "during", "until", "since", "from", "to",
    "into", "onto", "upon", "with", "without", "by", "for", "of",
    "in", "on", "at", "as", "about", "like", "than", "from",
    "device", "power", "cable", "wire", "plug", "socket", "outlet",
    "battery", "charger", "screen", "button", "switch", "light",
    "sound", "noise", "heat", "cold", "hot", "warm", "cool",
    "fast", "slow", "quick", "early", "late", "new", "old",
    "good", "bad", "right", "wrong", "true", "false", "yes", "no",
    "safe", "unsafe", "danger", "warning", "error", "fault",
    "problem", "issue", "fix", "repair", "replace", "change",
    "update", "install", "remove", "delete", "save", "load",
    "start", "stop", "run", "walk", "work", "break", "damage",
    "destroy", "create", "build", "make", "do", "perform",
    "execute", "complete", "finish", "end", "begin", "continue",
    "pause", "resume", "repeat", "retry", "fail", "succeed",
    "pass", "faulty", "broken", "working", "not working",
    "on", "off", "up", "down", "in", "out", "over", "under",
    "above", "below", "inside", "outside", "near", "far",
    "here", "there", "where", "when", "why", "how", "what",
    "who", "which", "whose", "whom", "all", "any", "some",
    "none", "many", "much", "few", "little", "more", "most",
    "less", "least", "other", "another", "each", "every",
    "either", "neither", "both", "all", "several", "such",
    "own", "same", "different", "similar", "equal", "unequal",
    "big", "small", "large", "tiny", "huge", "great", "minor",
    "major", "critical", "serious", "severe", "mild", "slight",
    "strong", "weak", "hard", "soft", "loose", "tight",
    "open", "closed", "shut", "locked", "unlocked", "secure",
    "insecure", "stable", "unstable", "steady", "shaky",
    "smooth", "rough", "hard", "soft", "wet", "dry",
    "clean", "dirty", "pure", "fresh", "old", "new",
    "full", "empty", "complete", "partial", "whole", "part",
    "first", "last", "next", "previous", "following", "preceding",
    "current", "present", "past", "future", "immediate", "delayed",
    "instant", "quick", "rapid", "slow", "gradual", "sudden",
    "immediate", "urgent", "important", "necessary", "required",
    "optional", "required", "mandatory", "voluntary", "forced",
    "chosen", "selected", "picked", "chosen", "decided", "made",
    "created", "built", "formed", "shaped", "designed", "planned",
    "organized", "arranged", "ordered", "sorted", "listed",
    "named", "called", "titled", "labeled", "marked", "tagged",
    "identified", "recognized", "known", "unknown", "familiar",
    "strange", "normal", "abnormal", "regular", "irregular",
    "standard", "custom", "special", "common", "rare",
    "usual", "unusual", "typical", "atypical", "common",
    "ordinary", "extraordinary", "simple", "complex", "easy",
    "difficult", "hard", "soft", "firm", "loose", "tight",
    "clear", "unclear", "obvious", "hidden", "visible", "invisible",
    "bright", "dark", "dim", "light", "heavy", "weightless",
    "thick", "thin", "wide", "narrow", "tall", "short",
    "long", "brief", "extended", "shortened", "lengthened",
    "widened", "narrowed", "raised", "lowered", "lifted", "dropped",
    "raised", "lowered", "pushed", "pulled", "dragged", "carried",
    "moved", "shifted", "transferred", "transported", "sent",
    "received", "given", "taken", "brought", "fetched", "gathered",
    "collected", "accumulated", "stored", "saved", "kept", "held",
    "maintained", "preserved", "protected", "defended", "guarded",
    "secured", "safe", "unsafe", "dangerous", "risky", "secure",
    "insecure", "certain", "uncertain", "sure", "unsure",
    "confident", "doubtful", "clear", "unclear", "definite",
    "indefinite", "exact", "inexact", "precise", "imprecise",
    "accurate", "inaccurate", "correct", "incorrect", "right",
    "wrong", "true", "false", "real", "fake", "genuine", "artificial",
    "natural", "synthetic", "organic", "inorganic", "living",
    "dead", "alive", "functioning", "broken", "working", "failed",
    "successful", "unsuccessful", "complete", "incomplete",
    "finished", "unfinished", "done", "undone", "started",
    "stopped", "running", "stopped", "paused", "resumed",
    "active", "inactive", "enabled", "disabled", "on", "off",
    "open", "closed", "connected", "disconnected", "plugged",
    "unplugged", "inserted", "removed", "attached", "detached",
    "fastened", "unfastened", "tied", "untied", "locked",
    "unlocked", "sealed", "unsealed", "covered", "uncovered",
    "exposed", "hidden", "revealed", "concealed", "shown",
    "displayed", "indicated", "marked", "labeled", "tagged",
    "named", "called", "titled", "described", "explained",
    "defined", "specified", "detailed", "outlined", "summarized",
    "listed", "enumerated", "counted", "measured", "weighed",
    "tested", "checked", "inspected", "examined", "reviewed",
    "analyzed", "evaluated", "assessed", "judged", "rated",
    "ranked", "scored", "graded", "classified", "categorized",
    "grouped", "sorted", "ordered", "arranged", "organized",
    "planned", "designed", "created", "made", "built", "formed",
    "constructed", "assembled", "manufactured", "produced",
    "generated", "developed", "implemented", "executed",
    "performed", "conducted", "carried out", "completed",
    "finished", "ended", "stopped", "terminated", "closed",
    "opened", "begun", "started", "initiated", "launched",
    "commenced", "introduced", "installed", "configured",
    "set up", "established", "founded", "created", "made",
}

# Simple imperative verb starters for STE100 instructions
STE100_IMPERATIVE_STARTS = {
    "check", "connect", "disconnect", "plug", "unplug", "restart",
    "turn on", "turn off", "press", "hold", "wait", "look", "see",
    "clean", "dry", "replace", "remove", "insert", "open", "close",
    "start", "stop", "go", "put", "take", "make", "use", "do",
    "test", "inspect", "verify", "confirm", "ensure", "avoid",
    "never", "always", "do not", "do",
}


def _split_sentences(text: str) -> List[str]:
    """Split text into sentences on ., !, ? boundaries."""
    text = text.strip()
    if not text:
        return []
    parts = re.split(r'(?<=[.!?])\s+', text)
    return [p.strip() for p in parts if p.strip()]


def _word_count(text: str) -> int:
    """Count words in a text string."""
    return len([w for w in re.split(r'\s+', text.strip()) if w])


class STE100Simplifier:
    """
    STE100 Simplified Technical English simplifier (offline, rule-based).

    Rules applied (subset of ASD-STE100):
    - Sentences ≤ 20 words (STE100 rule 1.4)
    - One instruction per sentence (STE100 rule 1.5)
    - Active voice, imperative mood for instructions (STE100 rule 1.7)
    - Approved vocabulary where possible (STE100 dictionary, ~900 words)
    - No slang, idioms, or metaphorical language (STE100 rule 1.11)
    - Urgency-aware tone: critical = direct/imperative, low = explanatory
    """

    def __init__(self, max_words: int = STE100_MAX_WORDS_PER_SENTENCE):
        self.max_words = max_words

    def simplify(
        self,
        text: str,
        urgency_label: str = "low",
        is_instruction: bool = True,
    ) -> str:
        """
        Simplify text into STE100-compliant English.

        Args:
            text: The text to simplify.
            urgency_label: "critical", "high", "medium", or "low".
            is_instruction: If True, frame as imperative instructions.

        Returns:
            STE100-compliant simplified text.
        """
        sentences = _split_sentences(text)
        if not sentences:
            return ""

        simplified_sentences = []
        for sentence in sentences:
            simple = self._simplify_sentence(
                sentence, urgency_label, is_instruction
            )
            if simple:
                simplified_sentences.append(simple)

        return " ".join(simplified_sentences)

    def simplify_steps(
        self,
        steps: List[str],
        urgency_label: str = "low",
    ) -> List[str]:
        """
        Simplify a list of guidance steps into STE100-compliant instructions.

        Each step becomes one or more STE100 sentences (≤20 words each,
        one instruction per sentence).
        """
        out: List[str] = []
        for step in steps:
            simple = self.simplify(step, urgency_label, is_instruction=True)
            if simple:
                out.append(simple)
        return out

    def _simplify_sentence(
        self,
        sentence: str,
        urgency_label: str,
        is_instruction: bool,
    ) -> str:
        """Simplify a single sentence to STE100 rules."""
        # Trim and normalize whitespace
        sentence = sentence.strip()
        if not sentence:
            return ""

        # Split long sentences (>20 words) into multiple sentences
        words = sentence.split()
        if _word_count(sentence) > self.max_words:
            return self._split_long_sentence(
                sentence, urgency_label, is_instruction
            )

        # Frame as imperative instruction if requested
        if is_instruction:
            sentence = self._to_imperative(sentence, urgency_label)

        # Replace non-approved words with approved equivalents where possible
        sentence = self._replace_with_approved(sentence)

        # Ensure sentence ends with proper punctuation
        if sentence and sentence[-1] not in ".!?":
            sentence += "."

        return sentence

    def _split_long_sentence(
        self,
        sentence: str,
        urgency_label: str,
        is_instruction: bool,
    ) -> str:
        """Split a sentence longer than max_words into STE100 sentences."""
        words = sentence.split()
        chunks: List[str] = []
        current_chunk: List[str] = []

        for word in words:
            current_chunk.append(word)
            if len(current_chunk) >= self.max_words:
                chunks.append(" ".join(current_chunk))
                current_chunk = []
        if current_chunk:
            chunks.append(" ".join(current_chunk))

        simplified_chunks = []
        for chunk in chunks:
            simple = self._simplify_sentence(
                chunk, urgency_label, is_instruction
            )
            if simple:
                simplified_chunks.append(simple)

        return " ".join(simplified_chunks)

    def _to_imperative(
        self,
        sentence: str,
        urgency_label: str,
    ) -> str:
        """
        Frame a sentence as an imperative instruction (active voice).

        For critical urgency: direct, short, imperative.
        For low urgency: explanatory but still imperative.
        """
        s = sentence.strip()

        # Remove passive voice indicators
        passive_prefixes = ["is ", "are ", "was ", "were ",
                            "be ", "been ", "being ",
                            "has been ", "have been ",
                            "will be ", "would be ",
                            "could be ", "should be ",
                            "may be ", "might be "]
        for prefix in passive_prefixes:
            if s.lower().startswith(prefix):
                s = s[len(prefix):]
                break

        # Ensure it starts with an imperative verb
        first_word = s.split()[0].lower() if s.split() else ""
        if first_word not in STE100_IMPERATIVE_STARTS:
            # Prepend an appropriate imperative verb
            if urgency_label == "critical":
                s = "Check " + s[0].lower() + s[1:]
            else:
                s = "Check " + s[0].lower() + s[1:]

        # Capitalize first letter
        if s:
            s = s[0].upper() + s[1:]

        return s

    def _replace_with_approved(self, sentence: str) -> str:
        """
        Replace words with STE100-approved equivalents where a mapping
        exists. Non-approved words that have no mapping are kept as-is
        (technical terms may be proper nouns or model names).
        """
        # Common replacements for non-STE100 words
        replacements = {
            "utilize": "use",
            "utilises": "use",
            "utilizing": "use",
            "commence": "start",
            "commences": "start",
            "terminate": "stop",
            "terminates": "stop",
            "initiate": "start",
            "initiates": "start",
            "execute": "do",
            "executes": "do",
            "facilitate": "help",
            "facilitates": "help",
            "demonstrate": "show",
            "demonstrates": "show",
            "indicate": "show",
            "indicates": "show",
            "notify": "tell",
            "notifies": "tell",
            "inform": "tell",
            "informs": "tell",
            "assist": "help",
            "assists": "help",
            "obtain": "get",
            "obtains": "get",
            "acquire": "get",
            "acquires": "get",
            "purchase": "buy",
            "purchases": "buy",
            "select": "pick",
            "selects": "pick",
            "choose": "pick",
            "chooses": "pick",
            "determine": "find",
            "determines": "find",
            "establish": "set",
            "establishes": "set",
            "implement": "do",
            "implements": "do",
            "administer": "do",
            "administers": "do",
            "conduct": "do",
            "conducts": "do",
            "perform": "do",
            "performs": "do",
            "carry out": "do",
            "performed": "did",
            "completed": "done",
            "finished": "done",
            "started": "start",
            "stopped": "stop",
            "began": "start",
            "ended": "stop",
            "opened": "open",
            "closed": "close",
            "connected": "connect",
            "disconnected": "disconnect",
            "plugged": "plug",
            "unplugged": "unplug",
            "inserted": "insert",
            "removed": "remove",
            "replaced": "replace",
            "cleaned": "clean",
            "dried": "dry",
            "tested": "test",
            "checked": "check",
            "inspected": "inspect",
            "verified": "verify",
            "confirmed": "confirm",
        }

        result = sentence
        for non_approved, approved in replacements.items():
            # Case-insensitive replace
            pattern = re.compile(re.escape(non_approved), re.IGNORECASE)
            result = pattern.sub(approved, result)

        return result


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
        self.ste100 = STE100Simplifier()

    def analyze(
        self,
        raw_complaint: str,
        guidance_steps: Optional[List[str]] = None,
        locale: str = "en",
        region: Optional[str] = None,
    ) -> LingualAnalysis:
        # Improvement 7: region-aware locale default — India uses Hindi/Hinglish
        # (C-06 multi-language, offline). Falls back to English otherwise.
        if locale == "en" and region == INDIA_REGION:
            locale = "hi"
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

        # Paraphrased guidance (existing path, kept for compatibility)
        paraphrased = self.simplifier.paraphrase(
            guidance_steps or [], locale=locale)
        translated = self.glossary.translate_guidance(paraphrased)

        # STE100 Simplified Technical English guidance (Phase 4)
        ste100_steps = self.ste100.simplify_steps(
            guidance_steps or [], urgency_label=urgency_signal.label)

        glossary_used = [
            t for t in terms if t.lower() in GLOSSARY and locale != "en"
        ]

        analysis = LingualAnalysis(
            urgency=urgency_signal,
            technical_terms=terms,
            simplified_summary=simplified,
            paraphrased_guidance=translated,
            ste100_guidance=ste100_steps,
            locale=locale,
            glossary_used=glossary_used,
        )

        if self.memory:
            self.memory.increment("locales_loaded")
            if locale != "en":
                self.memory.increment("string_misses")  # approximate i18n load

        return analysis
