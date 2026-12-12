from fastapi import FastAPI
from fastapi import HTTPException
import os
import urllib.request
import urllib.parse
import json

app = FastAPI(title="Trading Alert System")

@app.get("/")
def home():
    return {
        "status": "online",
        "system": "Trading Alert System"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/telegram-test")
def telegram_test():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        raise HTTPException(
            status_code=400,
            detail="Telegram credentials not configured"
        )

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": "Trading Alert System is online!"
    }).encode()

    try:
        req = urllib.request.Request(url, data=data)
        with urllib.request.urlopen(req, timeout=15) as response:
            return json.loads(response.read())
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Telegram message failed"
        )
