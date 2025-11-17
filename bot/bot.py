# coffee-ai-bot/bot/bot.py

"""
Telegram Bot для Coffee AI SaaS
"""

import asyncio
import logging
from datetime import datetime

from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import MenuButtonWebApp, WebAppInfo
from aiogram.fsm.storage.memory import MemoryStorage

from bot.config import BOT_TOKEN, WEBAPP_URL
from bot.keyboards import get_main_keyboard, get_back_keyboard
from bot.handlers import start, orders, bonuses, referral

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

bot = Bot(token=BOT_TOKEN, parse_mode="HTML")
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

def get_time_greeting() -> str:
    """Приветствие по времени суток"""
    hour = datetime.now().hour
    
    if hour < 6:
        return "Доброй ночи"
    elif hour < 12:
        return "Доброе утро"
    elif hour < 18:
        return "Добрый день"
    else:
        return "Добрый вечер"

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    """Команда /start"""
    user = message.from_user
    args = message.text.split()
    referral_code = args[1] if len(args) > 1 else None
    
    tenant_slug = "good-morning"
    
    if referral_code and referral_code.startswith("ref"):
        try:
            parts = referral_code.split("_")
            if len(parts) >= 2:
                tenant_slug = parts[1]
        except:
            pass
    
    greeting = get_time_greeting()
    
    welcome_text = f"""
{greeting}, <b>{user.first_name}</b>! ☕

Добро пожаловать в мир вкусного кофе!

<b>Что я умею:</b>
☕ Помогу выбрать и заказать кофе
🎁 Начислю бонусы за каждый заказ (3%)
⭐ Запомню ваш любимый напиток
💬 Отвечу на вопросы о кофе

<b>Нажмите «Открыть меню» чтобы начать!</b> 👇
"""
    
    try:
        await bot.set_chat_menu_button(
            chat_id=message.chat.id,
            menu_button=MenuButtonWebApp(
                text="☕ Открыть меню",
                web_app=WebAppInfo(url=f"{WEBAPP_URL}?tenant={tenant_slug}")
            )
        )
    except Exception as e:
        logger.warning(f"Menu button error: {e}")
    
    await message.answer(welcome_text, reply_markup=get_main_keyboard(tenant_slug))
    
    logger.info(f"Новый пользователь: {user.id} (@{user.username})")

@dp.callback_query(F.data == "my_bonuses")
async def show_bonuses(callback: types.CallbackQuery):
    """Показать бонусы"""
    bonus_points = 150
    
    bonus_text = f"""
🎁 <b>Ваши бонусы</b>

У вас: <b>{bonus_points} бонусов</b>

<i>1 бонус = 1 рубль</i>

Используйте бонусы при оплате заказа!
Максимум можно оплатить 30% от суммы.

💡 <b>Как получить больше:</b>
• Делайте заказы (3% кешбэк)
• Приглашайте друзей (100 за друга)
"""
    
    await callback.message.edit_text(bonus_text, reply_markup=get_back_keyboard())
    await callback.answer()

@dp.callback_query(F.data == "my_orders")
async def show_orders(callback: types.CallbackQuery):
    """История заказов"""
    orders_text = """
📋 <b>Ваши последние заказы</b>

1️⃣ <b>Капучино</b> — 250₽
   <i>2 дня назад</i>

2️⃣ <b>Латте + Круассан</b> — 350₽
   <i>3 дня назад</i>

3️⃣ <b>Эспрессо</b> — 150₽
   <i>5 дней назад</i>

<i>Откройте меню чтобы сделать новый заказ!</i> ☕
"""
    
    await callback.message.edit_text(orders_text, reply_markup=get_back_keyboard())
    await callback.answer()

@dp.callback_query(F.data == "referral")
async def show_referral(callback: types.CallbackQuery):
    """Реферальная ссылка"""
    user = callback.from_user
    bot_username = (await bot.get_me()).username
    
    referral_code = f"ref_good-morning_{user.id}"
    referral_link = f"https://t.me/{bot_username}?start={referral_code}"
    
    referral_text = f"""
🎁 <b>Приглашайте друзей!</b>

Ваша ссылка:
<code>{referral_link}</code>

<b>Вы получите:</b>
• 100 бонусов за друга
• Друг получит 50 бонусов

<i>Бонусы начисляются автоматически</i>
"""
    
    await callback.message.edit_text(referral_text, reply_markup=get_back_keyboard())
    await callback.answer()

@dp.callback_query(F.data == "back_to_main")
async def back_to_main(callback: types.CallbackQuery):
    """Назад в главное меню"""
    greeting = get_time_greeting()
    
    await callback.message.edit_text(
        f"{greeting}, <b>{callback.from_user.first_name}</b>! ☕\n\nВыберите действие:",
        reply_markup=get_main_keyboard()
    )
    await callback.answer()

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    """Помощь"""
    help_text = """
<b>☕ Команды бота:</b>

/start — Начать работу
/help — Эта справка

<b>🎁 Бонусы:</b>
• 3% от каждого заказа
• 100 за приглашенного друга
• До 30% можно оплатить бонусами

<b>💬 Поддержка:</b>
@coffee_ai_support
"""
    
    await message.answer(help_text)

@dp.message(F.text)
async def handle_text(message: types.Message):
    """Обработка текста"""
    text = message.text.lower()
    
    if any(word in text for word in ["кофе", "заказ", "меню"]):
        await message.answer("☕ Открывайте меню!", reply_markup=get_main_keyboard())
    elif any(word in text for word in ["бонус", "скидка"]):
        await show_bonuses(types.CallbackQuery(
            id="fake", from_user=message.from_user, message=message,
            chat_instance="fake", data="my_bonuses"
        ))
    else:
        await message.answer("Нажмите кнопку ниже 👇", reply_markup=get_main_keyboard())

async def on_startup():
    logger.info("🤖 Coffee AI Bot запускается...")
    
    commands = [
        types.BotCommand(command="start", description="🏠 Главное меню"),
        types.BotCommand(command="help", description="❓ Помощь"),
    ]
    await bot.set_my_commands(commands)
    
    logger.info("✅ Bot запущен")

async def on_shutdown():
    logger.info("🛑 Bot останавливается...")
    await bot.session.close()

async def main():
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    
    try:
        await dp.start_polling(bot, drop_pending_updates=True)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
