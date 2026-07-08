"""
brain/planner.py

Creates Noah's conversation plan.

The planner converts the emotional analysis into
a concrete conversational objective.
"""

from dataclasses import dataclass

from brain.wisdom import WisdomEngine


@dataclass
class ConversationPlan:

    goal: str

    wisdom: str

    tone: str

    ask_follow_up: bool


class ConversationPlanner:

    def __init__(self):

        self.wisdom_engine = WisdomEngine()

    # ----------------------------------------------------

    def create_plan(self, state):

        decision = self.wisdom_engine.decide(state)

        tone_map = {

            "comfort": "warm",

            "coach": "thoughtful",

            "teach": "clear",

            "celebrate": "playful",

            "calm": "gentle",

            "conversation": "friendly"

        }

        follow_up_map = {

            "comfort": True,

            "coach": True,

            "teach": True,

            "celebrate": True,

            "calm": True,

            "conversation": False

        }

        return ConversationPlan(

            goal=decision.response_goal,

            wisdom=decision.explanation,

            tone=tone_map.get(

                decision.strategy,

                "friendly"

            ),

            ask_follow_up=follow_up_map.get(

                decision.strategy,

                False

            )

        )