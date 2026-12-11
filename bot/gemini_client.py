
import os
import asyncio
from google import genai


class GeminiClient:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        self.model = os.getenv("GEMINI_MODEL")

        if not api_key:
            raise RuntimeError("GEMINI_API_KEY belum diatur!")

        if not self.model:
            raise RuntimeError("GEMINI_MODEL belum diatur!")

        self.client = genai.Client(api_key=api_key)

    async def generate_reply(self, prompt: str) -> str:
        try:
            response = await asyncio.wait_for(
                self.client.aio.models.generate_content(
                    model=self.model,
                    contents=prompt
                ),
                timeout=45
            )

            answer = response.text

            if not answer:
                return "Aduh, aku belum bisa menemukan jawabannya 😭"

            return answer.strip()

        except asyncio.TimeoutError:
            return "Maaf ya, aku agak lama merespons. Coba lagi sebentar 💜"

        except Exception as error:
            print(f"Gemini Error: {error}")
            return "Aduh, AI-ku sedang mengalami gangguan. Coba lagi nanti ya 💜"

    async def close(self):
        await self.client.aio.aclose()
