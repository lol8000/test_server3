from flask import Flask, request
import requests
import os

app = Flask(__name__)

BOT_TOKEN = os.getenv("7757901829:AAE_bfVde4-VxJhcY2BBSup4F2q1QV0fxo8")
BOT_NAME = os.getenv("BOT_NAME", "UNKNOWN")

@app.route("/update", methods=["POST"])
def update():
    data = request.json

    if "message" not in data:
        return "ok"

    chat_id = data["message"]["chat"]["id"]
    text = data["message"].get("text", "")

    reply = f"🤖 رد من السيرفر: {BOT_NAME}\n📩 رسالتك: {text}"

    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={
            "chat_id": chat_id,
            "text": reply
        }
    )

    print(f"Processed by {BOT_NAME}")
    return "ok"

@app.route("/health")
def health():
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
