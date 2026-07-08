import importlib


def test_config_reads_gemini_key_from_legacy_env_name(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.setenv("Gemini_APA_Key", "demo-key")

    import core.config as config_module

    config_module = importlib.reload(config_module)

    assert config_module.Config.GEMINI_API_KEY == "demo-key"
