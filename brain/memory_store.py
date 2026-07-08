"""
brain/memory_store.py

Stores important long-term memories.

The memory classifier decides WHICH file to save to.
This module simply saves the memory safely.
"""

import json
import os


class MemoryStore:

    def __init__(self):

        self.memory_folder = "memory"

        os.makedirs(
            self.memory_folder,
            exist_ok=True
        )

    # --------------------------------------------------

    def save(
        self,
        category,
        text
    ):

        filename = f"{category}.json"

        path = os.path.join(
            self.memory_folder,
            filename
        )

        # -------------------------
        # Load existing memories
        # -------------------------

        if os.path.exists(path):

            try:

                with open(
                    path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    memories = json.load(file)

            except Exception:

                memories = []

        else:

            memories = []

        # -------------------------
        # Avoid duplicates
        # -------------------------

        text = text.strip()

        for memory in memories:

            if memory.get("text", "").lower() == text.lower():

                return

        # -------------------------
        # Save memory
        # -------------------------

        memories.append(

            {
                "text": text
            }

        )

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                memories,
                file,
                indent=4,
                ensure_ascii=False
            )