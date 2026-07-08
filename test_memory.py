from brain.analyzer import ConversationState
from brain.memory_classifier import MemoryClassifier


def test_memory_classifier_detects_goals():
    state = ConversationState(
        emotion="neutral",
        intent="conversation",
        confidence=0.8,
        hidden_need="understanding",
        urgency="low",
    )

    category = MemoryClassifier().classify(
        state,
        "My dream is to become an AI Engineer."
    )

    assert category == "long_term"
