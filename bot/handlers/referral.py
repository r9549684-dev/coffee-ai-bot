# coffee-ai-bot/bot/handlers/referral.py

from aiogram import types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import logging

logger = logging.getLogger(__name__)

async def handle_referral(callback: types.CallbackQuery, bot):
    """Реферальная программа"""
    user = callback.from_user
    bot_info = await bot.get_me()
    
    referral_code = f"ref_good-morning_{user.id}"
    referral_link = f"https://t.me/{bot_info.username}?start={referral_code}"
    
    text = f"""
🎁 <b>Пригласите друга!</b>

Ваша ссылка:
<code>{referral_link}</code>

За каждого друга:
• Вы: 100 бонусов
• Друг: 50 бонусов
"""
    
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📤 Поделиться",
                    url=f"https://t.me/share/url?url={referral_link}"
                )
            ],
            [InlineKeyboardButton(text="◀️ Назад", callback_data="back_to_main")]
        ]
    )
    
    await callback.message.edit_text(text, reply_markup=keyboard)
