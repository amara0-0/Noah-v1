"""
brain/reflection.py

Noah reflects on every conversation.

Reflection is not shown to the user.

It helps Noah decide what should be remembered,
what should be followed up on later,
and whether the conversation was emotionally important.
"""


class ReflectionEngine:

    def reflect(self, state, user_message: str, response: str):

        reflection = {

            "should_follow_up": False,

            "remember": False,

            "importance": 1,

            "notes": []

        }

        # ---------------------------------
        # Emotional conversations
        # ---------------------------------

        if state.emotion in [

            "sad",

            "angry",

            "anxious"

        ]:

            reflection["should_follow_up"] = True

            reflection["importance"] = 4

            reflection["notes"].append(

                "User may need emotional follow-up."

            )

        # ---------------------------------
        # Happy moments
        # ---------------------------------

        if state.emotion == "happy":

            reflection["remember"] = True

            reflection["importance"] = 5

            reflection["notes"].append(

                "Remember this achievement."

            )

        # ---------------------------------
        # Questions
        # ---------------------------------

        if state.intent == "question":

            reflection["importance"] += 1

        # ---------------------------------
        # Long conversations
        # ---------------------------------

        if len(user_message) > 200:

            reflection["importance"] += 1

        return reflection