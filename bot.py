import os
from aiogram import Bot, Dispatcher, types
from aiogram.types import ParseMode
from aiogram.utils import executor

# === ВАЖНО ===
# ЗАМЕНИТЕ значения переменных окружения ниже на свои реальные данные
# ============================================
BOT_TOKEN = os.getenv("BOT_TOKEN", "7970855146:AAEjJz6UYbRPFyulHtjhoKcJTilVcPltqWs")
ADMIN_ID = int(os.getenv("ADMIN_ID", "5951412746"))
# ============================================

bot = Bot(token=BOT_TOKEN, parse_mode=ParseMode.HTML)
dp = Dispatcher(bot)

# Текст анкеты
QUESTIONNAIRE = """
🍪 ᴀнкᴇтᴀ:
∘вᴀωᴇ имя/псᴇвдоним? 
∘вᴀω возᴘᴀст?(ҕᴇᴘᴇм с ₁₃) 
∘вᴀω ник в мᴀинкᴘᴀфтᴇ?
∘кᴀкои ʏ вᴀс чᴀсовои пояс? 
∘джᴀвᴀ/ҕᴇдᴘок? 
∘сможᴇтᴇ ᴀктивить в чᴀтᴇ? 
∘сможᴇтᴇ чᴀсто появляться нᴀ съᴇмкᴀχ? 
°вᴀωᴀ вᴇᴘсия мᴀинкᴘᴀфтᴀ?
"""

@dp.message_handler(commands=['start'])
async def send_questionnaire(message: types.Message):
    await message.answer("Привет! Отправь ответы на вопросы ниже одним сообщением:")
    await message.answer(QUESTIONNAIRE)

@dp.message_handler()
async def forward_to_admin(message: types.Message):
    # Пересылаем ответы админу
    await bot.send_message(
        ADMIN_ID,
        f"Новая анкета от @{message.from_user.username or message.from_user.id}:

{message.text}"
    )
    await message.answer("Спасибо! Анкета отправлена на проверку.")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
