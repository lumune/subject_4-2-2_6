# Discord Webhook 定期送信（Python）

Python から Discord の Webhook に、**5分おき**にメッセージ（`5分経ったよ！`）を送信するスクリプトです。  
`requests` で送信し、`python-dotenv` で `.env` から Webhook URL を読み込み、`schedule` で定期実行します。

## 必要環境

- Python 3.x

## セットアップ

依存ライブラリをインストールします。

```bash
pip install requests python-dotenv schedule
```

`.env` を作成して Webhook URL を設定します。

```env
WEBHOOK_URL=https://discord.com/api/webhooks/xxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

> 注意: Webhook URL は **外部に漏らさないでください**（公開リポジトリにコミットしない）。

## 実行

```bash
python send_webhook.py
```

起動すると、5分ごとに Discord へメッセージを送信します。

## 停止

ターミナルで `Ctrl+C` を押して停止します。

## ファイル

- `send_webhook.py`: 定期送信スクリプト
- `.env`: Webhook URL（機密情報）
