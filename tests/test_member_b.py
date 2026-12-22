import pytest

import service
from ai_client import make_fake_ask

SAMPLE_REPLY = (
    "Q: 什麼是分層？\nA: 職責分離。\n\n"
    "Q: 為什麼用假 AI？\nA: 離線測試。\n\n"
    "Q: config 放什麼？\nA: 固定常數。"
)


def test_make_cards_success():
    res = service.make_cards("課堂筆記", "基礎", make_fake_ask(SAMPLE_REPLY))
    assert res["ok"] is True
    # 故意寫錯：實際產生 3 張，先寫 2 讓 CI 亮紅燈
    assert len(res["cards"]) == 2


@pytest.mark.parametrize("notes", [None, "", "   "])
def test_make_cards_blank_notes(notes):
    res = service.make_cards(notes, "基礎", make_fake_ask(SAMPLE_REPLY))
    assert res["ok"] is False
    assert res["message"] == "請先貼上筆記內容。"


def test_make_cards_notes_too_long():
    res = service.make_cards("字" * 1001, "基礎", make_fake_ask(SAMPLE_REPLY))
    assert res["ok"] is False
    assert res["message"] == "筆記太長，請在 1000 字以內。"


def test_make_cards_invalid_level():
    res = service.make_cards("課堂筆記", "無效難度", make_fake_ask(SAMPLE_REPLY))
    assert res["ok"] is False
    assert res["message"] == "請選擇難度。"