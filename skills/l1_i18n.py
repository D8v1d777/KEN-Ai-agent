"""
Ken - L1 Multi-Language (i18n)
==============================
All user-facing content externalized into offline string bundles.
≥3 launch languages (en, es, fr, de). No network-dependent translation.
Missing strings fall back to English and are logged (F-08).

Counters: locales_loaded, string_misses, fallback_to_en
Fallback: F-08 - Missing localized string -> English bundle, log miss
Real-data source: locale data from translator communities (TRAINING_SOURCES.md)
Built from scratch - authored for Ken.
"""

from typing import Dict, Optional

from core.config import (
    DEFAULT_LOCALE,
    FALLBACK_F08,
    SKILL_L1,
    SUPPORTED_LOCALES,
)
from storage.memory import KenMemory


# Offline string bundles. Keys are used by the interface and skills;
# values are per-locale translations. Bundles ship with the app.
STRINGS: Dict[str, Dict[str, str]] = {
    "en": {
        "app.name": "Ken",
        "app.tagline": "Technical troubleshooting agent",
        "prompt": "Describe your technical problem:",
        "verdict.resolved": "Resolved",
        "verdict.guided": "Guided",
        "verdict.escalated": "Escalated - contact a technician",
        "reason.prefix": "Reason:",
        "fix.prefix": "Safe fix:",
        "guidance.prefix": "What to do:",
        "recall.found": "Real-data matches found:",
        "recall.cause": "Likely cause:",
        "recall.action": "Recommended action:",
        "recall.sources": "Sources:",
        "escalation.summary": "Escalation summary:",
        "escalation.contact": "Contact a qualified technician with this summary.",
        "probe.ok": "Check passed",
        "probe.blocked": "Check blocked (safety)",
        "turn.time": "Turn time",
        "traceability": "Traceability",
        "scope.refusal": "I'm strictly a technical troubleshooting agent "
        "(Wi-Fi, phones, TVs, laptops, IoT, hardware, networking). "
        "I can't help with that.",
        "goodbye": "Goodbye.",
        "voice.off": "Voice is off. Enable it in settings for offline STT/TTS.",
    },
    "es": {
        "app.name": "Ken",
        "app.tagline": "Agente de solución de problemas técnicos",
        "prompt": "Describe su problema técnico:",
        "verdict.resolved": "Resuelto",
        "verdict.guided": "Guiado",
        "verdict.escalated": "Escalado - contacte a un técnico",
        "reason.prefix": "Razón:",
        "fix.prefix": "Corrección segura:",
        "guidance.prefix": "Qué hacer:",
        "recall.found": "Coincidencias de datos reales encontradas:",
        "recall.cause": "Causa probable:",
        "recall.action": "Acción recomendada:",
        "recall.sources": "Fuentes:",
        "escalation.summary": "Resumen de escalación:",
        "escalation.contact": "Contacte a un técnico calificado con este resumen.",
        "probe.ok": "Comprobación superada",
        "probe.blocked": "Comprobación bloqueada (seguridad)",
        "turn.time": "Tiempo de turno",
        "traceability": "Trazabilidad",
        "scope.refusal": "Soy un agente estrictamente de solución de problemas "
        "técnicos (Wi-Fi, teléfonos, televisores, portátiles, IoT, hardware, redes). "
        "No puedo ayudar con eso.",
        "goodbye": "Adiós.",
        "voice.off": "La voz está desactivada. Actívela en la configuración para STT/TTS sin conexión.",
    },
    "fr": {
        "app.name": "Ken",
        "app.tagline": "Agent de dépannage technique",
        "prompt": "Décrivez votre problème technique :",
        "verdict.resolved": "Résolu",
        "verdict.guided": "Guidé",
        "verdict.escalated": "Escaladé - contactez un technicien",
        "reason.prefix": "Raison :",
        "fix.prefix": "Correction sûre :",
        "guidance.prefix": "Que faire :",
        "recall.found": "Correspondances de données réelles trouvées :",
        "recall.cause": "Cause probable :",
        "recall.action": "Action recommandée :",
        "recall.sources": "Sources :",
        "escalation.summary": "Résumé d'escalade :",
        "escalation.contact": "Contactez un technicien qualifié avec ce résumé.",
        "probe.ok": "Vérification réussie",
        "probe.blocked": "Vérification bloquée (sécurité)",
        "turn.time": "Temps de tour",
        "traceability": "Traçabilité",
        "scope.refusal": "Je suis un agent strictement dédié au dépannage "
        "technique (Wi-Fi, téléphones, téléviseurs, ordinateurs portables, IoT, matériel, réseaux). "
        "Je ne peux pas aider avec cela.",
        "goodbye": "Au revoir.",
        "voice.off": "La voix est désactivée. Activez-la dans les paramètres pour la STT/TTS hors ligne.",
    },
    "de": {
        "app.name": "Ken",
        "app.tagline": "Technischer Fehlerbehebungs-Agent",
        "prompt": "Beschreiben Sie Ihr technisches Problem:",
        "verdict.resolved": "Gelöst",
        "verdict.guided": "Geführt",
        "verdict.escalated": "Eskaliert - Techniker kontaktieren",
        "reason.prefix": "Grund:",
        "fix.prefix": "Sichere Korrektur:",
        "guidance.prefix": "Was zu tun ist:",
        "recall.found": "Übereinstimmende reale Daten gefunden:",
        "recall.cause": "Wahrscheinliche Ursache:",
        "recall.action": "Empfohlene Aktion:",
        "recall.sources": "Quellen:",
        "escalation.summary": "Zusammenfassung der Eskalation:",
        "escalation.contact": "Kontaktieren Sie einen qualifizierten Techniker mit dieser Zusammenfassung.",
        "probe.ok": "Prüfung bestanden",
        "probe.blocked": "Prüfung blockiert (Sicherheit)",
        "turn.time": "Zeit pro Vorgang",
        "traceability": "Nachvollziehbarkeit",
        "scope.refusal": "Ich bin ein Agent ausschließlich für technische Fehlerbehebung "
        "(Wi-Fi, Telefone, Fernseher, Laptops, IoT, Hardware, Netzwerke). "
        "Ich kann dabei nicht helfen.",
        "goodbye": "Auf Wiedersehen.",
        "voice.off": "Die Sprache ist deaktiviert. Aktivieren Sie sie in den Einstellungen für Offline-STT/TTS.",
    },
}


class L1MultiLanguage:
    """
    L1 - Multi-Language (i18n).

    Externalizes all user-facing strings into offline bundles.
    Missing strings fall back to English and are logged (F-08).
    """

    def __init__(self, memory: KenMemory, locale: str = DEFAULT_LOCALE):
        self.memory = memory
        self.locale = locale if locale in SUPPORTED_LOCALES else DEFAULT_LOCALE
        self.memory.increment("locales_loaded")

    def t(self, key: str, locale: Optional[str] = None) -> str:
        """
        Translate a string key for the active (or given) locale.

        Falls back to English and logs a miss (F-08) when the string
        is unavailable in the requested locale.
        """
        target = locale if locale in SUPPORTED_LOCALES else self.locale
        bundle = STRINGS.get(target, {})
        if key in bundle:
            return bundle[key]

        # F-08: missing localized string -> English fallback, log miss
        self.memory.increment("string_misses")
        self.memory.increment("fallback_to_en")
        en_bundle = STRINGS.get("en", {})
        return en_bundle.get(key, key)

    def set_locale(self, locale: str) -> bool:
        if locale in SUPPORTED_LOCALES:
            self.locale = locale
            self.memory.increment("locales_loaded")
            return True
        return False
