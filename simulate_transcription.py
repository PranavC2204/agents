# simulate_transcription.py
import asyncio
from interrupt_handler import InterruptHandler

class FakeAgent:
    def __init__(self):
        self._speaking = False

    async def stop_tts(self):
        print("[FakeAgent] stop_tts called -> Agent will stop speaking now.")
        self._speaking = False

    async def handle_user_transcript(self, text, confidence):
        print(f"[FakeAgent] handle_user_transcript received: '{text}' (conf={confidence:.2f})")

async def run_simulation():
    agent = FakeAgent()
    handler = InterruptHandler(agent)

    print("\n=== SIM: Agent starts speaking ===")
    handler.set_agent_speaking(True)
    await handler.on_transcription("uh", 0.4)
    await handler.on_transcription("umm", 0.9)
    await handler.on_transcription("umm stop", 0.95)

    print("\n=== SIM: Agent is now idle (not speaking) ===")
    handler.set_agent_speaking(False)
    await handler.on_transcription("uh", 0.5)
    await handler.on_transcription("please pause playback", 0.8)

if __name__ == "__main__":
    asyncio.run(run_simulation())
