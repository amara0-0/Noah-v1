"""
core/error_handler.py

Handles runtime errors from Noah's AI services.
"""

from google.genai.errors import ClientError


class ErrorHandler:

    @staticmethod
    def handle(error: Exception) -> str:

        if isinstance(error, ClientError):
            error_text = str(error)

            if "RESOURCE_EXHAUSTED" in error_text:
                return (
                    "I'm thinking a little slower than usual right now, Kitten. "
                    "Looks like I've reached my conversation limit for the moment. "
                    "Give me a minute and try again."
                )

            if "API_KEY" in error_text.upper():
                return (
                    "It seems my connection to my brain isn't configured correctly."
                )

            return (
                "Something unexpected happened while I was thinking. "
                "Could you try asking me again?"
            )

        if isinstance(error, ConnectionError):
            return (
                "I can't seem to reach the internet right now."
            )

        print(error)

        return (
            "Something unexpected happened, Kitten. "
            "Let's try that again."
        )
