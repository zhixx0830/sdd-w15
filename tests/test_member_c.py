import service
from ai_client import make_fake_ask


def test_parse_cards_basic():
    cards = service.parse_cards("Q: 問題一\nA: 答案一")
    assert len(cards) == 1
    assert cards[0] == {"q": "問題一", "a": "答案一"}


def test_make_cards_invalid_format():
    res = service.make_cards("課堂筆記", "基礎", make_fake_ask("沒有 QA 的內容"))
    assert res["ok"] is False
    assert res["message"] == "AI 回覆格式不正確，請再試一次。"


def test_make_cards_ai_error():
    def broken_ask(prompt):
        raise RuntimeError("連線逾時")

    res = service.make_cards("課堂筆記", "進階", broken_ask)
    assert res["ok"] is False
    # 故意寫錯：實際訊息是「AI 暫時無法回應，請稍後再試。」
    assert res["message"] == "AI 暫時無法回應，請稍後再試。"
