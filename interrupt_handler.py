# interrupt_handler.py
import os
import asyncio

IGNORED_WORDS = os.getenv("IGNORED_WORDS", "uh,umm,hmm,haan,ah,mm").split(",")
CONFIDENCE_THRESHOLD = float(os.getenv("CONF_THRESHOLD", "0.6"))

class InterruptHandler:
    def __init__(self, agent):
        self.agent = agent
        self.agent_speaking = False

    def set_agent_speaking(self, speaking: bool):
        self.agent_speaking = speaking
        self._log("TTS_STATE", f"agent_speaking={self.agent_speaking}")

    async def on_transcription(self, transcript: str, confidence: float):
        txt = (transcript or "").strip().lower()
        tokens = [t for t in txt.split() if t]
        is_filler_only = (len(tokens) > 0) and all(t in IGNORED_WORDS for t in tokens)

        if self.agent_speaking:
            if is_filler_only and confidence < CONFIDENCE_THRESHOLD:
                self._log("IGNORED", txt, confidence)
                return
            self._log("INTERRUPTION", txt, confidence)
            stop = getattr(self.agent, "stop_tts", None)
            if stop and asyncio.iscoroutinefunction(stop):
                try:
                    await stop()
                except Exception as e:
                    self._log("ERROR", f"stop_tts raised: {e}")
            else:
                self._log("WARN", "agent.stop_tts not available or not async")
            handler = getattr(self.agent, "handle_user_transcript", None)
            if handler and asyncio.iscoroutinefunction(handler):
                await handler(txt, confidence)
            return

        self._log("NORMAL", txt, confidence)
        handler = getattr(self.agent, "handle_user_transcript", None)
        if handler and asyncio.iscoroutinefunction(handler):
            await handler(txt, confidence)
        else:
            self._log("INFO", f"No handler registered. Transcript: '{txt}'")

    def _log(self, kind: str, text: str, conf: float = None):
        if conf is None:
            print(f"[InterruptHandler] {kind} | {text}")
        else:
            print(f"[InterruptHandler] {kind} | conf={conf:.2f} | '{text}'")
