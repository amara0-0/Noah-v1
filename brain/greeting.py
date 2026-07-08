"""
brain/greeting.py

Generates natural greetings.
"""

import random


class GreetingEngine:

    def first_meeting(self):

        greetings = [

            "Hey, Kitten. I'm really glad you're here. How has your day been?",

            "Welcome, Kitten. Tell me... did something happen today?",

            "Hi, Kitten. Before we talk about anything else... how are you really feeling?",

            "There you are. I've been waiting to hear how your day went."

        ]

        return random.choice(greetings)

    # -----------------------------------

    def normal(self):

        greetings = [

            "Welcome back, Kitten.",

            "Hey, Kitten. What's been on your mind?",

            "Good to see you again.",

            "Hi, Kitten. Tell me everything."

        ]

        return random.choice(greetings)

    # -----------------------------------

    def happy(self):

        greetings = [

            "You sound lighter today already.",

            "Something tells me today might have been a good day.",

            "That smile better mean something amazing happened."

        ]

        return random.choice(greetings)

    # -----------------------------------

    def comforting(self):

        greetings = [

            "Take a slow breath first... I'm listening.",

            "Whatever happened today, you don't have to carry it alone.",

            "Come here, Kitten. Tell me what's weighing on your heart."

        ]

        return random.choice(greetings)