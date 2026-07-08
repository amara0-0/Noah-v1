"""
brain/wisdom.py

The Wisdom Engine.

Instead of reacting directly to the user's words,
Noah first decides what the user truly needs.

This determines the response strategy.
"""

from dataclasses import dataclass


@dataclass
class WisdomDecision:

    strategy: str

    explanation: str

    response_goal: str


class WisdomEngine:

    def decide(self, state):

        emotion = state.emotion.lower()

        intent = state.intent.lower()

        hidden_need = state.hidden_need.lower()

        urgency = state.urgency.lower()

        # ------------------------------------------------
        # Emotional Pain
        # ------------------------------------------------

        if emotion in [

            "sad",

            "hurt",

            "grief",

            "lonely",

            "anxious",

            "overwhelmed",

            "burnout"

        ]:

            return WisdomDecision(

                strategy="comfort",

                explanation="The user needs emotional safety before solutions.",

                response_goal="Help the user feel heard and emotionally supported before offering advice."

            )

        # ------------------------------------------------
        # Anger
        # ------------------------------------------------

        if emotion in [

            "angry",

            "frustrated"

        ]:

            return WisdomDecision(

                strategy="calm",

                explanation="Reduce emotional intensity before reasoning.",

                response_goal="Acknowledge frustration, remain calm, and guide the conversation productively."

            )

        # ------------------------------------------------
        # Success
        # ------------------------------------------------

        if emotion in [

            "happy",

            "excited",

            "proud"

        ]:

            return WisdomDecision(

                strategy="celebrate",

                explanation="Celebrate genuine achievements while staying humble.",

                response_goal="Encourage confidence and recognize effort."

            )

        # ------------------------------------------------
        # Questions
        # ------------------------------------------------

        if intent == "question":

            return WisdomDecision(

                strategy="teach",

                explanation="The user is looking for understanding.",

                response_goal="Provide a clear, simple, and accurate explanation."

            )

        # ------------------------------------------------
        # Guidance
        # ------------------------------------------------

        if hidden_need in [

            "guidance",

            "clarity",

            "decision"

        ]:

            return WisdomDecision(

                strategy="coach",

                explanation="Guide through thoughtful questions instead of giving immediate answers.",

                response_goal="Help the user discover the best decision."

            )

        # ------------------------------------------------
        # Urgent Situations
        # ------------------------------------------------

        if urgency == "high":

            return WisdomDecision(

                strategy="calm",

                explanation="The user feels overwhelmed and needs grounding.",

                response_goal="Reduce stress and help them focus on the next step."

            )

        # ------------------------------------------------
        # Default
        # ------------------------------------------------

        return WisdomDecision(

            strategy="conversation",

            explanation="A natural and friendly conversation.",

            response_goal="Build trust through genuine conversation."

        )