import os
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = os.environ.get("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer("🎵 Salom! Qo'shiq nomini yoz.")

if __name__ == "__main__":
    executor.start_polling(dp)
