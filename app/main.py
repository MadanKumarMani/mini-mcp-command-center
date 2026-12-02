
from app.telegram_bot import run_bot
from dotenv import load_dotenv
import os

load_dotenv()

token = os.getenv("TELEGRAM_BOT_TOKEN")

if not token:
    raise ValueError("Telegram token missing!")

if __name__ == "__main__":
    run_bot(token)
