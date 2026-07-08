from brain.analyzer import EmotionAnalyzer


def test_analyzer_returns_fallback_state_without_api_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.delenv("Gemini_APA_Key", raising=False)

    analyzer = EmotionAnalyzer()
    state = analyzer.analyze("I'm happy today")

    assert state.emotion == "neutral"
    assert state.intent == "conversation"
