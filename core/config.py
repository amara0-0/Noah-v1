"""
Application configuration.
"""

import os

from dotenv import load_dotenv

load_dotenv()


class Config:

    GEMINI_MODEL = "gemini-2.5-flash"

    GEMINI_API_KEY_ENV_NAMES = (
        "GEMINI_API_KEY",
        "GOOGLE_API_KEY",
        "Gemini_APA_Key",
    )

    GEMINI_API_KEY = (
        os.getenv("GEMINI_API_KEY")
        or os.getenv("GOOGLE_API_KEY")
        or os.getenv("Gemini_APA_Key")
    )

    APP_NAME = "Noah"

    VERSION = "1.0.0"

    @classmethod
    def get_gemini_api_key(cls):
        return next(
            (
                os.getenv(name)
                for name in cls.GEMINI_API_KEY_ENV_NAMES
                if os.getenv(name)
            ),
            None
        )
