# AI 讀書卡片產生器（老師參考版）

貼上一段課堂筆記、選擇難度，系統請 Groq 產生 3 張「問題／答案」複習卡片。

## 執行

1. `pip install -r requirements.txt`
2. 複製 `.env.example` 成 `.env`，填入自己的 Groq key
3. `python app.py`（沒有 key：`python app.py --fake`）

## 測試

`python -m pytest -q`（不需要 key）

## 分層

| 檔案 | 職責 |
|---|---|
| config.py | 設定 |
| ai_client.py | AI 呼叫（真的 Groq 與假的 AI） |
| service.py | 應用邏輯 |
| app.py | 介面 |

## 分工表

| 成員編號 | 姓名 | 學號 | GitHub 帳號 |
|---|---|---|---|
| 1 | 許芷嫙|411312367|zhixx0830|
| 2 | 陳沂蔓|411312529|MM33366|
| 3 | 黃筱嵐|411312642|xiaolan709|
