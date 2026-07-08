"""
brain/analyzer.py

AI-powered conversation analyzer.

Uses Gemini to understand:
- Emotion
- Intent
- Hidden Need
- Urgency

Falls back safely if the AI analysis fails.
"""

from dataclasses import dataclass

from llm.analyzer_client import AnalyzerClient


@dataclass
class ConversationState:

    emotion: str
    intent: str
    confidence: float

    hidden_need: str
    urgency: str


class EmotionAnalyzer:

    def __init__(self):

        self.client = AnalyzerClient()

    # --------------------------------------------------

    def analyze(self, message: str) -> ConversationState:

        try:

            result = self.client.analyze(
                message
            )

            return ConversationState(

                emotion=result.get(
                    "emotion",
                    "neutral"
                ),

                intent=result.get(
                    "intent",
                    "conversation"
                ),

                confidence=float(
                    result.get(
                        "confidence",
                        0.80
                    )
                ),

                hidden_need=result.get(
                    "hidden_need",
                    "understanding"
                ),

                urgency=result.get(
                    "urgency",
                    "low"
                )

            )

        except Exception:

            return ConversationState(

                emotion="neutral",

                intent="conversation",

                confidence=0.50,

                hidden_need="understanding",

                urgency="low"

            )