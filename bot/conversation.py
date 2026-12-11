
from .gemini_client import GeminiClient
from .personality import build_system_prompt
from .emotion import Emotion
from .relationship import Relationship
from .memory import Memory


class ConversationManager:
    def __init__(self, gemini):
        self.gemini = gemini
        self.users = {}

    def get_user(self, user_id):
        user_id = str(user_id)

        if user_id not in self.users:
            self.users[user_id] = {
                "emotion": Emotion(),
                "relationship": Relationship(),
                "memory": Memory(),
                "history": []
            }

        return self.users[user_id]

    async def chat(self, user_id, user_name, message):
        user = self.get_user(user_id)

        emotion = user["emotion"]
        relationship = user["relationship"]
        memory = user["memory"]
        history = user["history"]

        system_prompt = build_system_prompt(user_name)

        prompt = f"""
{system_prompt}

KONDISI EMOSI:
{emotion.get_all()}

TINGKAT HUBUNGAN:
{relationship.get_level()}

INGATAN TENTANG PENGGUNA:
{memory.build_context()}

RIWAYAT PERCAKAPAN:
{history[-10:]}

PESAN PENGGUNA:
{message}

Balas secara natural sesuai kepribadianmu.
"""

        reply = await self.gemini.generate_reply(prompt)

        history.append({
            "user": message,
            "assistant": reply
        })

        history[:] = history[-20:]

        return reply

    def get_profile(self, user_id):
        user = self.get_user(user_id)

        return {
            "emotion": user["emotion"].get_all(),
            "relationship": user["relationship"].get_profile(),
            "memory": user["memory"].get_all()
        }
