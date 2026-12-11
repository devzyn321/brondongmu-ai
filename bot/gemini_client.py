
import os
import asyncio
import random
from google import genai
from google.genai import types


class GeminiClient:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        self.model = os.getenv("GEMINI_MODEL")

        if not api_key:
            raise RuntimeError("GEMINI_API_KEY belum diatur!")

        if not self.model:
            raise RuntimeError("GEMINI_MODEL belum diatur!")

        self.client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(
                timeout=60000,
                retry_options=types.HttpRetryOptions(
                    attempts=4,
                    initial_delay=2,
                    max_delay=20,
                    exp_base=2,
                    jitter=1,
                    http_status_codes=[
                        408, 429, 500, 502, 503, 504
                    ],
                ),
            ),
        )

        self.semaphore = asyncio.Semaphore(3)

    async def generate_reply(self, prompt: str) -> str:
        async with self.semaphore:
            for attempt in range(3):
                try:
                    response = await asyncio.wait_for(
                        self.client.aio.models.generate_content(
                            model=self.model,
                            contents=prompt,
                        ),
                        timeout=75,
                    )

                    answer = response.text

                    if answer and answer.strip():
                        return answer.strip()

                    return "Hmm, aku belum menemukan kata-kata yang pas 😭 Coba tanya lagi ya."

                except asyncio.TimeoutError:
                    print(
                        f"Gemini timeout, percobaan {attempt + 1}/3"
                    )

                except Exception as error:
                    print(
                        f"Gemini Error [{attempt + 1}/3]: {error}"
                    )

                    error_text = str(error).lower()

                    # Jangan mengulang error konfigurasi/model
                    permanent_errors = [
                        "api key",
                        "permission_denied",
                        "unauthenticated",
                        "not found",
                        "404",
                    ]

                    if any(item in error_text for item in permanent_errors):
                        break

                if attempt < 2:
                    delay = (2 ** (attempt + 1)) + random.uniform(0, 1)
                    await asyncio.sleep(delay)

            return (
                "Aduh, Gemini lagi sibuk banget 😭💜 "
                "Kasih aku waktu sebentar, lalu coba kirim pesan lagi ya."
            )

    async def close(self):
        await self.client.aio.aclose()
