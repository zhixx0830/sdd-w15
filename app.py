"""介面層（UI）：只負責畫面，把輸入交給 service，再把結果顯示出來。

這一層的規矩：
- 只有這個檔案可以 import gradio。
- 不組 prompt、不解析 AI 回覆、不判斷規則。

執行：python app.py（Colab 請把最後一行改成 demo.launch(share=True)）
沒有 key 也想看畫面：python app.py --fake
"""
import sys

import gradio as gr

import service
from ai_client import make_fake_ask, make_groq_ask
from config import APP_TITLE, LEVELS

FAKE_REPLY = ("Q: 什麼是分層架構？\nA: 把程式依職責分成幾層，每層只做自己的事。\n\n"
              "Q: 為什麼 service 不直接 import groq？\nA: AI 函式從外面傳進來，才能換成假的 AI 測試。\n\n"
              "Q: config.py 放什麼？\nA: 各層共用的固定值。")


def get_ask():
    if "--fake" in sys.argv:
        return make_fake_ask(FAKE_REPLY)
    return make_groq_ask()


def on_click(notes, level):
    try:
        ask = get_ask()
    except RuntimeError as e:          # 沒有 key
        return f"【無法處理】{e}"
    result = service.make_cards(notes, level, ask)
    if not result["ok"]:
        return f"【無法處理】{result['message']}"
    return f"【完成】{result['message']}\n\n" + service.format_cards(result["cards"])


with gr.Blocks(title=APP_TITLE) as demo:
    gr.Markdown("貼上課堂筆記並選擇難度，按下按鈕即可產生 3 張複習卡片。")    notes = gr.Textbox(label="貼上課堂筆記（1000 字以內）", lines=8)
    level = gr.Dropdown(choices=LEVELS, value=LEVELS[0], label="難度")
    btn = gr.Button("產生卡片")
    out = gr.Markdown()
    btn.click(on_click, inputs=[notes, level], outputs=out)

if __name__ == "__main__":
    demo.launch()
