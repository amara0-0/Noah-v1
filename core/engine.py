"""
core/engine.py

The heart of Noah.

Pipeline

User
 ↓
Conversation Memory
 ↓
AI Analysis
 ↓
Conversation Planning
 ↓
Relevant Memory Retrieval
 ↓
Prompt Building
 ↓
Gemini
 ↓
Response Validation
 ↓
Reflection
 ↓
Growth Tracking
 ↓
Memory Classification
 ↓
Memory Storage
"""

from brain.conversation import ConversationMemory
from brain.analyzer import EmotionAnalyzer
from brain.planner import ConversationPlanner
from brain.memory_retriever import MemoryRetriever
from brain.memory_classifier import MemoryClassifier
from brain.memory_store import MemoryStore
from brain.validator import ResponseValidator
from brain.reflection import ReflectionEngine
from brain.growth import GrowthEngine

from llm.prompt_builder import PromptBuilder
from llm.gemini_client import GeminiClient

from core.error_handler import ErrorHandler


class NoahEngine:

    def __init__(self):

        self.conversation = ConversationMemory()

        self.analyzer = EmotionAnalyzer()

        self.planner = ConversationPlanner()

        self.memory_retriever = MemoryRetriever()

        self.memory_classifier = MemoryClassifier()

        self.memory_store = MemoryStore()

        self.prompt_builder = PromptBuilder()

        self.gemini = GeminiClient()

        self.validator = ResponseValidator()

        self.reflection = ReflectionEngine()

        self.growth = GrowthEngine()

    # -----------------------------------------------------

    def chat(self, user_message):

        # Save user message

        self.conversation.add_user_message(
            user_message
        )

        # Analyze message

        state = self.analyzer.analyze(
            user_message
        )

        # Decide response strategy

        plan = self.planner.create_plan(
            state
        )

        # Retrieve memories

        memories = self.memory_retriever.retrieve(
            user_message
        )

        # Conversation history

        history = self.conversation.get_context()

        # Build prompt

        prompt = self.prompt_builder.build(

            user_message=user_message,

            state=state,

            plan=plan,

            conversation_context=history,

            memories=memories

        )

        # Generate reply

        try:

            reply = self.gemini.generate(
                prompt
            )

            reply = self.validator.validate(
                reply
            )

        except Exception as error:

            reply = ErrorHandler.handle(
                error
            )

        # Save Noah reply

        self.conversation.add_noah_message(
            reply
        )

        # Reflection

        try:

            self.reflection.reflect(

                state,

                user_message,

                reply

            )

        except Exception:

            pass

        # Growth tracking

        try:

            self.growth.update(

                state,

                user_message

            )

        except Exception:

            pass

        # Save long-term memory

        try:

            category = self.memory_classifier.classify(

                state,

                user_message

            )

            self.memory_store.save(

                category,

                user_message

            )

        except Exception:

            pass

        return reply