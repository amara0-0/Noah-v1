"""
brain/conversation.py

Keeps track of the current conversation.
This is Noah's short-term memory.

Unlike long-term memory, this only remembers
the recent conversation while the program
is running.
"""

from collections import deque


class ConversationMemory:

    def __init__(self, max_messages=8):

        self.history = deque(maxlen=max_messages)

    # -----------------------------------------

    def add_user_message(self, message: str):

        self.history.append({

            "role": "user",

            "content": message

        })

    # -----------------------------------------

    def add_noah_message(self, message: str):

        self.history.append({

            "role": "assistant",

            "content": message

        })

    # -----------------------------------------

    def get_context(self):

        if len(self.history) == 0:

            return "No previous conversation."

        conversation = []

        for item in self.history:

            speaker = "Amara"

            if item["role"] == "assistant":

                speaker = "Noah"

            conversation.append(

                f"{speaker}: {item['content']}"

            )

        return "\n".join(conversation)

    # -----------------------------------------

    def clear(self):

        self.history.clear()