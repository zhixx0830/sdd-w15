"""AI 呼叫層：只負責「把一段指令送給 AI、拿回一段文字」。

這一層的規矩：
- 只有這個檔案可以 import groq。
- 不組 prompt、不解析回覆、不判斷規則（那些在 service）。
- 真的 AI 與假的 AI 都是「給一段 prompt、回一段文字」的函式，可以互換。
"""
import os
import time

from config import MODEL


def make_groq_ask(model=MODEL, max_retries=2):
    """真的 AI：讀 .env 裡的 GROQ_API_KEY，回傳一個 ask(prompt) 函式。"""
    from dotenv import load_dotenv
    load_dotenv()
    key = os.environ.get("GROQ_API_KEY")
    if not key:
        raise RuntimeError("找不到 GROQ_API_KEY，請建立 .env")

    from groq import Groq
    client = Groq(api_key=key)

    def ask(prompt):
        for attempt in range(max_retries + 1):
            try:
                resp = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": prompt}])
                return resp.choices[0].message.content or ""
            except Exception as e:
                if "429" in str(e) and attempt < max_retries:
                    time.sleep(5 * (attempt + 1))   # 額度用完，等一下再試
                    continue
                raise                               # 交給 service 處理
        return ""
    return ask


def make_fake_ask(reply):
    """假 AI：不論收到什麼 prompt，都回傳 reply。給測試與沒有 key 時練習用，不連網。"""
    def ask(prompt):
        return reply
    return ask
