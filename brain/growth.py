"""
brain/growth.py

Tracks Amara's personal growth over time.

Unlike memory, this doesn't remember facts.

It remembers personal development.
"""

from dataclasses import dataclass


@dataclass
class GrowthProfile:

    confidence: int = 0

    resilience: int = 0

    discipline: int = 0

    curiosity: int = 0

    communication: int = 0

    emotional_awareness: int = 0


class GrowthEngine:

    def __init__(self):

        self.profile = GrowthProfile()

    # -------------------------------------------------

    def update(self, state, user_message: str):

        text = user_message.lower()

        # ---------- Confidence ----------

        if any(word in text for word in [

            "i did it",

            "i passed",

            "i succeeded",

            "i won",

            "i achieved",

            "i finished"

        ]):

            self.profile.confidence += 1

        # ---------- Resilience ----------

        if any(word in text for word in [

            "i'll try again",

            "i won't quit",

            "i learned",

            "i'll keep going"

        ]):

            self.profile.resilience += 1

        # ---------- Curiosity ----------

        if state.intent == "question":

            self.profile.curiosity += 1

        # ---------- Emotional Awareness ----------

        if state.emotion in [

            "sad",

            "anxious",

            "angry"

        ]:

            self.profile.emotional_awareness += 1

    # -------------------------------------------------

    def summary(self):

        return f"""
Confidence: {self.profile.confidence}
Resilience: {self.profile.resilience}
Discipline: {self.profile.discipline}
Curiosity: {self.profile.curiosity}
Communication: {self.profile.communication}
Emotional Awareness: {self.profile.emotional_awareness}
"""