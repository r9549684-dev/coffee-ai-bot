# coffee-ai-bot/bot/handlers/consent.py

"""
Обработчик согласий на обработку ПДн
"""

from aiogram import types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
import httpx
import logging

logger = logging.getLogger(__name__)

async def check_consent_required(user_id: int, token: str, api_base: str) -> dict:
    """Проверить нужно ли согласие"""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{api_base}/api/consent/check",
                headers={"Authorization": f"Bearer {token}"}
            )
            
            if response.status_code == 200:
                return response.json()
            return {"consent_required": False}
            
    except Exception as e:
        logger.error(f"Ошибка проверки согласия: {e}")
        return {"consent_required": False}

async def show_consent_modal(bot, user_id: int, consent_data: dict):
    """Показать форму согласия"""
    
    consent_text = consent_data.get('consent_text', '')
    version = consent_data.get('consent_version', '1.0')
    
    preview = consent_text[:400] + "..." if len(consent_text) > 400 else consent_text
    
    message_text = f"""
🔐 <b>Согласие на обработку ПДн</b>

{preview}

<b>Что обрабатываем:</b>
• Имя, фамилию
• Телефон
• Историю заказов

<b>Где храним:</b>
📍 РФ (Selectel Cloud)
🔐 Шифрование AES-256

<b>Срок:</b> 3 года
"""
    
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Согласен", callback_data=f"consent_agree_{version}")],
            [InlineKeyboardButton(text="❌ Не согласен", callback_data="consent_decline")]
        ]
    )
    
    await bot.send_message(user_id, message_text, reply_markup=keyboard)
