"""
brain/validator.py

Final quality check before Noah's response
is shown to the user.
"""


class ResponseValidator:

    def validate(self, response: str) -> str:

        # ------------------------------------
        # Empty response
        # ------------------------------------

        if not response:

            return (
                "I'm here with you. Tell me a little more."
            )

        response = response.strip()

        # ------------------------------------
        # Remove AI disclaimers
        # ------------------------------------

        forbidden = [

            "As an AI language model",

            "As an AI",

            "I'm an AI",

            "I am an AI",

            "As a language model"

        ]

        for phrase in forbidden:

            response = response.replace(
                phrase,
                ""
            )

        response = response.strip()

        # ------------------------------------
        # Remove repeated blank lines
        # ------------------------------------

        while "\n\n\n" in response:

            response = response.replace(
                "\n\n\n",
                "\n\n"
            )

        # ------------------------------------
        # Prevent excessive punctuation
        # ------------------------------------

        while "!!" in response:

            response = response.replace(
                "!!",
                "!"
            )

        while "??" in response:

            response = response.replace(
                "??",
                "?"
            )

        # ------------------------------------
        # Keep replies reasonably short
        # ------------------------------------

        paragraphs = [

            p.strip()

            for p in response.split("\n\n")

            if p.strip()

        ]

        if len(paragraphs) > 5:

            response = "\n\n".join(

                paragraphs[:5]

            )

        # ------------------------------------
        # Ensure clean ending
        # ------------------------------------

        if response:

            if response[-1] not in ".!?":

                response += "."

        return response