from brain.prompts import build_system_prompt


def test_system_prompt_contains_noah_identity():
    assert "Always remain Noah." in build_system_prompt()
