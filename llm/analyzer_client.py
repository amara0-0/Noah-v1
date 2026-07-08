"""
llm/analyzer_client.py

Uses Gemini to analyze the user's message.

Returns structured JSON that Noah's brain can use.
"""

import json
from google import genai

from core.config import Config


class AnalyzerClient:

    def __init__(self):

        api_key = Config.get_gemini_api_key()

        if not api_key:
            self.client = None
            self.model = Config.GEMINI_MODEL
            return

        self.client = genai.Client(
            api_key=api_key
        )

        self.model = Config.GEMINI_MODEL

    # --------------------------------------------------

    def analyze(self, message: str):

        if self.client is None:

            return {
                "emotion": "neutral",
                "intent": "conversation",
                "hidden_need": "understanding",
                "urgency": "low",
                "confidence": 0.50
            }

        prompt = f"""
You are an AI conversation analyzer.

Analyze the user's message.

Return ONLY valid JSON.

Example:

{{
    "emotion":"happy",
    "intent":"share_success",
    "hidden_need":"celebration",
    "urgency":"low",
    "confidence":0.96
}}

Rules:

Emotion must be one of:
happy
sad
angry
anxious
neutral

Intent must be one of:
conversation
question
seek_support
share_success
vent

Hidden Need examples:
understanding
guidance
comfort
clarity
celebration
connection

Urgency:
low
medium
high

User message:

{message}
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        text = response.text.strip()

        # Remove Markdown code fences if Gemini adds them
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        try:
            return json.loads(text)

        except Exception:

            return {
                "emotion": "neutral",
                "intent": "conversation",
                "hidden_need": "understanding",
                "urgency": "low",
                "confidence": 0.50
            }
