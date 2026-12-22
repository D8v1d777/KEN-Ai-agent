"""
Ken - V1 Offline STT (Speech-to-Text)
=====================================
Opt-in, offline speech input. Defaults off (C-05). No cloud APIs
(no ElevenLabs). Backed by local engines (Vosk / Whisper.cpp) behind
this interface so the engine can be swapped without touching Ken's
loop.

Counters: stt_requests, stt_confidence_avg, stt_fallbacks_to_text
Fallback: F-07 - Fall back to text input; never block diagnosis on voice failure
Real-data source: Vosk STT, Whisper.cpp documentation (TRAINING_SOURCES.md)
Built from scratch - interface + decision logic authored for Ken.
"""

from dataclasses import dataclass
from typing import Optional

from core.config import (
    FALLBACK_F07,
    SKILL_V1,
    VOICE_ENABLED_DEFAULT,
    VOICE_NO_CLOUD_API,
    VOICE_OFFLINE_ONLY,
)
from storage.memory import KenMemory


@dataclass
class STTResult:
    """Result of offline speech-to-text."""
    text: str
    confidence: float
    engine: str
    offline: bool
    source_ids: list


class V1OfflineSTT:
    """
    V1 - Offline STT (opt-in).

    Provides speech-to-text using only offline, local engines. Voice
    is opt-in and defaults off; a voice failure never blocks diagnosis
    (falls back to text per F-07).
    """

    def __init__(self, memory: KenMemory, enabled: bool = VOICE_ENABLED_DEFAULT):
        self.memory = memory
        self.enabled = enabled
        # Engine handle, loaded on demand (C-03: low RAM)
        self._engine = None
        self._engine_name: str = ""

    def enable(self) -> bool:
        """Opt-in: enable voice input. Loads the offline engine on demand."""
        if not VOICE_OFFLINE_ONLY or VOICE_NO_CLOUD_API is False:
            return False
        self.enabled = True
        return True

    def disable(self) -> None:
        self.enabled = False
        self._unload_engine()

    def transcribe(self, audio_path: str) -> STTResult:
        """
        Transcribe an audio file offline.

        Args:
            audio_path: Path to a local audio file.

        Returns:
            STTResult: transcribed text, confidence, engine name.
        """
        self.memory.increment("stt_requests")
        self.memory.record_skill("current_case", SKILL_V1)

        if not self.enabled:
            # Voice off - caller should use text input (F-07 fallback)
            return STTResult(
                text="", confidence=0.0, engine="none", offline=True,
                source_ids=[],
            )

        engine = self._load_engine()
        try:
            text, confidence = engine.transcribe(audio_path)
        except Exception:
            # F-07: voice failure -> fall back to text, never block
            self.memory.increment("stt_fallbacks_to_text")
            return STTResult(
                text="", confidence=0.0, engine=self._engine_name, offline=True,
                source_ids=[],
            )

        prev_avg = self.memory.get("stt_confidence_avg")
        count = self.memory.get("stt_requests")
        if count and count > 1:
            new_avg = ((prev_avg * (count - 1)) + confidence) / count
        else:
            new_avg = confidence
        self.memory.set("stt_confidence_avg", round(new_avg, 3))

        return STTResult(
            text=text, confidence=confidence, engine=self._engine_name,
            offline=True, source_ids=["VOSK-STT", "WHISPER-CPP"],
        )

    # ------------------------------------------------------------------
    # Private: on-demand engine loading (C-03 - unload when idle)
    # ------------------------------------------------------------------
    def _load_engine(self):
        if self._engine is not None:
            return self._engine
        # Prefer Vosk (small, offline), then Whisper.cpp.
        # Actual engine bindings are imported lazily so Ken's baseline
        # RAM stays < 120 MB when voice is off.
        try:
            from vosk import Model, KaldiRecognizer  # type: ignore
            import wave
            self._engine = _VoskEngine()
            self._engine_name = "vosk"
        except Exception:
            try:
                import whispercpp  # type: ignore
                self._engine = _WhisperCppEngine()
                self._engine_name = "whisper.cpp"
            except Exception:
                # No offline STT engine installed - fall back to text (F-07)
                self.memory.increment("stt_fallbacks_to_text")
                self._engine = _NullEngine()
                self._engine_name = "none"
        return self._engine

    def _unload_engine(self) -> None:
        self._engine = None
        self._engine_name = ""


class _VoskEngine:
    def transcribe(self, audio_path: str):
        import wave
        from vosk import Model, KaldiRecognizer
        wf = wave.open(audio_path, "rb")
        model = Model("models/vosk-small")  # path configurable at deploy
        rec = KaldiRecognizer(model, wf.getframerate())
        result_text = ""
        while True:
            data = wf.readframes(4000)
            if len(data) == 0:
                break
            if rec.AcceptWaveform(data):
                import json
                result_text += json.loads(rec.Result()).get("text", "")
        result_text += json.loads(rec.FinalResult()).get("text", "")
        return result_text.strip(), 0.8


class _WhisperCppEngine:
    def transcribe(self, audio_path: str):
        import whispercpp
        model = whispercpp.Whisper("base.en")
        text = model.transcribe(audio_path)
        return text.strip(), 0.85


class _NullEngine:
    def transcribe(self, audio_path: str):
        return "", 0.0
