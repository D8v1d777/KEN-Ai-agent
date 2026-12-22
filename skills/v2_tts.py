"""
Ken - V2 Offline TTS (Text-to-Speech)
=====================================
Opt-in, offline speech output. Defaults off (C-05). Good quality,
no cloud APIs (no ElevenLabs). Backed by local Piper TTS behind this
interface so the engine can be swapped without touching Ken's loop.

Counters: tts_requests, tts_failures, tts_fallbacks_to_text
Fallback: F-07 - Fall back to text output; never block diagnosis on voice failure
Real-data source: Piper TTS documentation (TRAINING_SOURCES.md)
Built from scratch - interface + decision logic authored for Ken.
"""

from dataclasses import dataclass
from typing import Optional

from core.config import (
    FALLBACK_F07,
    SKILL_V2,
    VOICE_ENABLED_DEFAULT,
    VOICE_NO_CLOUD_API,
    VOICE_OFFLINE_ONLY,
)
from storage.memory import KenMemory


@dataclass
class TTSResult:
    """Result of offline text-to-speech."""
    spoken: bool
    engine: str
    offline: bool
    fallback_to_text: bool
    source_ids: list


class V2OfflineTTS:
    """
    V2 - Offline TTS (opt-in).

    Renders Ken's guidance and verdicts to speech using only offline,
    local engines. Voice is opt-in and defaults off; a TTS failure
    falls back to text (F-07) and never blocks diagnosis.
    """

    def __init__(self, memory: KenMemory, enabled: bool = VOICE_ENABLED_DEFAULT):
        self.memory = memory
        self.enabled = enabled
        self._engine = None
        self._engine_name: str = ""

    def enable(self) -> bool:
        """Opt-in: enable voice output. Loads the offline engine on demand."""
        if not VOICE_OFFLINE_ONLY or VOICE_NO_CLOUD_API is False:
            return False
        self.enabled = True
        return True

    def disable(self) -> None:
        self.enabled = False
        self._unload_engine()

    def speak(self, text: str) -> TTSResult:
        """
        Speak text offline.

        Args:
            text: Text to render to speech.

        Returns:
            TTSResult: whether it was spoken, engine used, offline flag.
        """
        self.memory.increment("tts_requests")
        self.memory.record_skill("current_case", SKILL_V2)

        if not self.enabled:
            return TTSResult(
                spoken=False, engine="none", offline=True,
                fallback_to_text=True, source_ids=[],
            )

        engine = self._load_engine()
        try:
            engine.speak(text)
            return TTSResult(
                spoken=True, engine=self._engine_name, offline=True,
                fallback_to_text=False, source_ids=["PIPER-TTS"],
            )
        except Exception:
            # F-07: TTS failure -> fall back to text, never block
            self.memory.increment("tts_failures")
            self.memory.increment("tts_fallbacks_to_text")
            return TTSResult(
                spoken=False, engine=self._engine_name, offline=True,
                fallback_to_text=True, source_ids=["PIPER-TTS"],
            )

    # ------------------------------------------------------------------
    # Private: on-demand engine loading (C-03 - unload when idle)
    # ------------------------------------------------------------------
    def _load_engine(self):
        if self._engine is not None:
            return self._engine
        try:
            import piper  # type: ignore
            self._engine = _PiperEngine()
            self._engine_name = "piper"
        except Exception:
            # No offline TTS engine installed - fall back to text (F-07)
            self.memory.increment("tts_fallbacks_to_text")
            self._engine = _NullEngine()
            self._engine_name = "none"
        return self._engine

    def _unload_engine(self) -> None:
        self._engine = None
        self._engine_name = ""


class _PiperEngine:
    def speak(self, text: str):
        import piper
        # Piper voice model path configurable at deploy; defaults off.
        voice = piper.Voice.load("models/piper/en_US-lessac-medium.onnx")
        voice.speak(text)


class _NullEngine:
    def speak(self, text: str):
        pass
