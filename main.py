import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from aiogram.filters import CommandStart
from aiogram.client.session.aiohttp import AiohttpSession

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

session = AiohttpSession(proxy="socks5://127.0.0.1:2080")
bot = Bot(token=TOKEN, session=session)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_command(message):
    await message.answer(
        "Привет! Я Дон Кихот!\n"
        "Готов отправиться со мной в приключение?"
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())