# coffee-ai-bot/bot/keyboards.py

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

def get_main_keyboard(tenant_slug: str = "good-morning") -> InlineKeyboardMarkup:
    """Главная клавиатура с кнопкой Mini App"""
    
    from bot.config import WEBAPP_URL
    
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="☕ Открыть меню",
                    web_app=WebAppInfo(url=f"{WEBAPP_URL}?tenant={tenant_slug}")
                )
            ],
            [
                InlineKeyboardButton(text="🎁 Мои бонусы", callback_data="my_bonuses"),
                InlineKeyboardButton(text="📋 История", callback_data="my_orders")
            ],
            [
                InlineKeyboardButton(text="🔗 Пригласить друга", callback_data="referral")
            ]
        ]
    )
    return keyboard

def get_back_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура с кнопкой назад"""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_main")]
        ]
    )
