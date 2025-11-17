# coffee-ai-bot/bot/handlers/bonuses.py

from aiogram import types
import logging

logger = logging.getLogger(__name__)

async def handle_bonuses(callback: types.CallbackQuery):
    """Показать бонусы"""
    from bot.keyboards import get_back_keyboard
    
    bonus_text = """
🎁 <b>Ваши бонусы</b>

Баланс: <b>150 бонусов</b>

1 бонус = 1 рубль
Используйте до 30% от суммы

Заказывайте и копите бонусы! ☕
"""
    
    await callback.message.edit_text(bonus_text, reply_markup=get_back_keyboard())
