"""商業規則層（Service）：系統「該怎麼做」都寫在這裡。

這一層的規矩：
- 不 import groq、不 import gradio。
- AI 函式由外面傳進來（ask），所以可以換成假的 AI 來測試。
- make_cards 一律回傳 {"ok": True/False, "message": 給使用者看的話, "cards": 卡片清單}。
"""
from config import CARD_COUNT, LEVELS, MAX_INPUT_CHARS


def _result(ok, message, cards=None):
    return {"ok": ok, "message": message, "cards": cards or []}


def build_prompt(notes, level, n=CARD_COUNT):
    """組出給 AI 的指令：要包含難度、張數與回覆格式。"""
    return (
        f"你是大學課程的助教。請根據下面的課堂筆記，出 {n} 張「{level}」難度的複習卡片。\n"
        "每張卡片用兩行回覆：第一行以「Q: 」開頭寫問題，第二行以「A: 」開頭寫答案。\n"
        "卡片之間空一行，不要寫其他說明。\n\n"
        f"筆記：\n{notes}"
    )


def parse_cards(text):
    """把 AI 的回覆轉成 [{"q": 問題, "a": 答案}, ...]；沒有成對的 Q/A 就回傳空清單。"""
    cards, question = [], None
    for line in (text or "").splitlines():
        line = line.strip().replace("：", ":")
        if line[:2].upper() == "Q:":
            question = line[2:].strip()
        elif line[:2].upper() == "A:" and question:
            cards.append({"q": question, "a": line[2:].strip()})
            question = None
    return cards


def make_cards(notes, level, ask):
    """整合入口：檢查輸入 → 問 AI → 解析成卡片。"""
    if notes is None or notes.strip() == "":
        return _result(False, "請先貼上筆記內容。")
    if len(notes) > MAX_INPUT_CHARS:
        return _result(False, f"筆記太長，請在 {MAX_INPUT_CHARS} 字以內。")
    if level not in LEVELS:
        return _result(False, "請選擇難度。")
    try:
        reply = ask(build_prompt(notes, level))
    except Exception:
        return _result(False, "AI 暫時無法回應，請稍後再試。")
    cards = parse_cards(reply)
    if not cards:
        return _result(False, "AI 回覆格式不正確，請再試一次。")
    return _result(True, f"已產生 {len(cards)} 張卡片。", cards)


def format_cards(cards):
    """把卡片轉成 Markdown 給介面顯示。"""
    return "\n\n".join(f"**Q{i}. {c['q']}**\n\nA：{c['a']}"
                       for i, c in enumerate(cards, start=1))
def count_cards(cards):
    """回傳卡片張數。"""
    return len(cards or [])
