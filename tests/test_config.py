from config import APP_TITLE, CARD_COUNT, LEVELS, MAX_INPUT_CHARS, MODEL


def test_config_values():
    assert APP_TITLE == "AI 讀書卡片產生器"
    assert MODEL == "openai/gpt-oss-20b"
    assert MAX_INPUT_CHARS == 1000
    assert CARD_COUNT == 3


def test_levels_contain_defaults():
    assert "基礎" in LEVELS
    assert "進階" in LEVELS