"""
brain/memory_classifier.py

Determines whether a user's message should become
a long-term memory and which memory category it belongs to.
"""


class MemoryClassifier:

    def classify(self, state, message):

        text = message.lower()

        # ------------------------------------------------
        # Personal Profile
        # ------------------------------------------------

        profile_keywords = [

            "my name",

            "i am",

            "i'm",

            "i study",

            "i work",

            "my age",

            "my birthday",

            "my hometown"

        ]

        # ------------------------------------------------
        # Preferences
        # ------------------------------------------------

        preference_keywords = [

            "i like",

            "i love",

            "i enjoy",

            "my favorite",

            "i prefer",

            "i hate"

        ]

        # ------------------------------------------------
        # People
        # ------------------------------------------------

        people_keywords = [

            "my friend",

            "my sister",

            "my brother",

            "my mother",

            "my father",

            "my husband",

            "my wife",

            "my boyfriend",

            "my girlfriend"

        ]

        # ------------------------------------------------
        # Experiences
        # ------------------------------------------------

        experience_keywords = [

            "today",

            "yesterday",

            "last week",

            "happened",

            "experienced",

            "went to",

            "travelled",

            "visited"

        ]

        # ------------------------------------------------
        # Long-Term Goals
        # ------------------------------------------------

        goal_keywords = [

            "my goal",

            "my dream",

            "i want to",

            "i hope to",

            "my ambition",

            "my plan"

        ]

        # ------------------------------------------------

        if any(k in text for k in profile_keywords):
            return "profile"

        if any(k in text for k in preference_keywords):
            return "preferences"

        if any(k in text for k in people_keywords):
            return "people"

        if any(k in text for k in experience_keywords):
            return "experiences"

        if any(k in text for k in goal_keywords):
            return "long_term"

        # ------------------------------------------------
        # Emotional conversations
        # ------------------------------------------------

        if state.emotion in [

            "sad",

            "happy",

            "angry",

            "anxious"

        ]:

            return "experiences"

        # ------------------------------------------------

        return "long_term"