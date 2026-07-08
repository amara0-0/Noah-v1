"""
brain/memory_retriever.py
"""

import json
import os


class MemoryRetriever:

    def __init__(self):

        self.memory_folder = "memory"

        self.memory_files = [

            "profile.json",

            "preferences.json",

            "people.json",

            "experiences.json",

            "long_term.json"

        ]

    # ------------------------------------------------

    def retrieve(self, user_message):

        keywords = user_message.lower().split()

        results = []

        for filename in self.memory_files:

            path = os.path.join(
                self.memory_folder,
                filename
            )

            if not os.path.exists(path):
                continue

            try:

                with open(
                    path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    data = json.load(file)

            except Exception:
                continue

            # --------------------------------------
            # PROFILE.JSON (dictionary)
            # --------------------------------------

            if isinstance(data, dict):

                for key, value in data.items():

                    text = f"{key}: {value}"

                    score = self._score(
                        text,
                        keywords
                    )

                    if score:

                        results.append({

                            "text": text,

                            "score": score

                        })

            # --------------------------------------
            # MEMORY FILES (lists)
            # --------------------------------------

            elif isinstance(data, list):

                for item in data:

                    if isinstance(item, dict):

                        text = item.get(
                            "text",
                            ""
                        )

                    elif isinstance(item, str):

                        text = item

                    else:

                        continue

                    score = self._score(
                        text,
                        keywords
                    )

                    if score:

                        results.append({

                            "text": text,

                            "score": score

                        })

        results.sort(

            key=lambda x: x["score"],

            reverse=True

        )

        return results[:5]

    # ------------------------------------------------

    def _score(self, text, keywords):

        score = 0

        lower = text.lower()

        for word in keywords:

            if len(word) < 3:
                continue

            if word in lower:
                score += 1

        return score