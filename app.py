# main.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()

WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")

def send_discord_message(content: str, username: str | None = None):
    if not WEBHOOK_URL:
        raise RuntimeError("DISCORD_WEBHOOK_URL が設定されていません")

    payload = {
        "content": content,          # メッセージ本文
    }

    if username:
        payload["username"] = username  # 表示名を一時的に上書き

    response = requests.post(WEBHOOK_URL, json=payload)

    if response.status_code == 204:
        print("メッセージ送信成功")
    else:
        print(f"送信失敗: {response.status_code}, {response.text}")

if __name__ == "__main__":
    send_discord_message("Webhook からのテスト通知です！", username="通知Bot")
