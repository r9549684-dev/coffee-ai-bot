# coffee-ai-bot/bot/handlers/start.py

from aiogram import types
from aiogram.types import WebAppInfo
import logging

logger = logging.getLogger(__name__)

async def handle_start(message: types.Message, tenant_slug: str = "good-morning"):
    """Обработчик /start"""
    from bot.keyboards import get_main_keyboard
    
    user = message.from_user
    greeting = get_time_greeting()
    
    text = f"{greeting}, <b>{user.first_name}</b>! ☕\n\nДобро пожаловать!"
    
    await message.answer(text, reply_markup=get_main_keyboard(tenant_slug))

def get_time_greeting():
    from datetime import datetime
    hour = datetime.now().hour
    if hour < 12: return "Доброе утро"
    elif hour < 18: return "Добрый день"
    else: return "Добрый вечер"
