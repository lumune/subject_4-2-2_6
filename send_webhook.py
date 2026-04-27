import os
import random
import sys
import time

import requests
import schedule
from dotenv import load_dotenv

load_dotenv()
WEBHOOK_URL = os.getenv("WEBHOOK_URL")

MESSAGES = [
    "今日もここまで来られたの、えらいよ ☕️",
    "深呼吸しよ。大丈夫、ゆっくりでいい 🌿",
    "疲れたら休んでいいんだよ。自分にやさしくね 🫧",
    "小さな一歩でも前進。ちゃんと進んでるよ 👣",
    "できない日があってもOK。あなたの価値は変わらないよ 🌙",
    "無理しすぎないでね。あなたはもう十分がんばってる 💛",
    "今のあなたに、そっとエールを送るよ 🕊️",
]


def send_discord_webhook() -> None:
    if not WEBHOOK_URL:
        print("環境変数 WEBHOOK_URL が設定されていません。", file=sys.stderr)
        sys.exit(1)

    message = random.choice(MESSAGES)
    print(f"送信メッセージ: {message}")
    payload = {"content": message}

    try:
        response = requests.post(WEBHOOK_URL, json=payload, timeout=10)
        response.raise_for_status()
        print(f"送信成功: status={response.status_code}")
    except requests.exceptions.HTTPError:
        print(
            f"送信失敗: status={response.status_code}, body={response.text}",
            file=sys.stderr,
        )
        sys.exit(1)
    except requests.exceptions.RequestException as error:
        print(f"送信失敗: 通信エラー - {error}", file=sys.stderr)
        sys.exit(1)
    except Exception as error:
        print(f"送信失敗: 予期しないエラー - {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    if not WEBHOOK_URL:
        print("環境変数 WEBHOOK_URL が設定されていません。", file=sys.stderr)
        sys.exit(1)

    schedule.every(3).minutes.do(send_discord_webhook)
    print("3分ごとの定期送信を開始しました。終了するには Ctrl+C を押してください。")

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n停止しました。")
