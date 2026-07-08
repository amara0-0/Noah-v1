"""
llm/gemini_client.py

Official Gemini client for Noah.

Handles:
- API connection
- Response generation
- Friendly error messages
"""

from google import genai

from core.config import Config


class GeminiClient:

    def __init__(self):

        api_key = Config.get_gemini_api_key()

        if not api_key:
            self.client = None
            self.model = Config.GEMINI_MODEL
            return

        self.client = genai.Client(
            api_key=api_key
        )

        # Fast and inexpensive model
        self.model = Config.GEMINI_MODEL

    # -------------------------------------------------

    def generate(self, prompt: str) -> str:

        if self.client is None:

            return (
                "Noah is almost ready, but the Gemini API key is missing. "
                "Add GEMINI_API_KEY or GOOGLE_API_KEY in your deployment secrets."
            )

        try:

            response = self.client.models.generate_content(

                model=self.model,

                contents=prompt

            )

            # Safety check

            if not hasattr(response, "text"):

                return (
                    "I'm having trouble forming a response right now."
                )

            text = response.text.strip()

            if not text:

                return (
                    "I'm not sure how to respond to that yet."
                )

            return text

        except Exception as e:

            error = str(e).lower()

            # ----------------------------
            # Quota exceeded
            # ----------------------------

            if "429" in error or "quota" in error:

                return (
                    "I've reached my current Gemini API quota. "
                    "Please wait a little while before we continue."
                )

            # ----------------------------
            # Invalid API Key
            # ----------------------------

            if "401" in error or "api key" in error:

                return (
                    "I couldn't authenticate with the Gemini API. "
                    "Please check the API key."
                )

            # ----------------------------
            # Network
            # ----------------------------

            if "connection" in error or "network" in error:

                return (
                    "I'm having trouble connecting to the internet."
                )

            # ----------------------------
            # Unknown
            # ----------------------------

            return (
                f"Something unexpected happened:\n\n{e}"
            )
