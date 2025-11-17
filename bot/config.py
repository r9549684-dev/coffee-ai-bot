# coffee-ai-bot/bot/config.py

import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
WEBAPP_URL = os.getenv("WEBAPP_URL", "http://localhost:8080")

if not BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN не установлен")
