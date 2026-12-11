
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    DISCORD_TOKEN = os.getenv("DISCORD_TOKEN", "")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "")
    OWNER_ID = os.getenv("OWNER_ID", "")

    DATA_DIR = os.getenv("DATA_DIR", "./data")

    @classmethod
    def validate(cls):
        missing = []

        if not cls.DISCORD_TOKEN:
            missing.append("DISCORD_TOKEN")

        if not cls.GEMINI_API_KEY:
            missing.append("GEMINI_API_KEY")

        if not cls.GEMINI_MODEL:
            missing.append("GEMINI_MODEL")

        if missing:
            raise RuntimeError(
                "Environment variables belum diisi: "
                + ", ".join(missing)
            )
