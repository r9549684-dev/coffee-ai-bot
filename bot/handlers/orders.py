# coffee-ai-bot/bot/handlers/orders.py

from aiogram import types
import logging

logger = logging.getLogger(__name__)

async def handle_orders(callback: types.CallbackQuery):
    """Показать историю заказов"""
    from bot.keyboards import get_back_keyboard
    
    orders_text = """
📋 <b>Последние заказы</b>

1️⃣ Капучино — 250₽ (2 дня назад)
2️⃣ Латте — 300₽ (4 дня назад)

<i>Откройте меню для нового заказа</i>
"""
    
    await callback.message.edit_text(orders_text, reply_markup=get_back_keyboard())
