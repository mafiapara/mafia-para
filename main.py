import logging
import asyncio
import random
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message
from aiohttp import web

# Telegram tokeningiz
BOT_TOKEN = "8203003241:AAF-F2NbjFHKO466sJBwS3m4MhyF_Pj2iPo"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

group_members = {}

@dp.message(Command("start"), lambda message: message.chat.type == "private")
async def start_private(message: Message):
    await message.answer(
        "Assalomu alaykum! Men guruhlarda Mafia o'yinidan keyin tasodifiy "
        "1 ta juftlikni (parani) aniqlab beradigan botman.\n\n"
        "Meni guruhga qo'shing va guruhda /para buyrug'ini bering!"
    )

@dp.message(lambda message: message.chat.type in ["group", "supergroup"])
async def track_members(message: Message):
    chat_id = message.chat.id
    user_id = message.from_user.id
    name = message.from_user.full_name

    if chat_id not in group_members:
        group_members[chat_id] = {}

    group_members[chat_id][user_id] = name

    if message.text and message.text.startswith("/para"):
        members = group_members[chat_id]

        if len(members) < 2:
            await message.answer(
                "❌ Juftlik tanlash uchun guruhda kamida 2 ta faol a'zo bo'lishi kerak!"
            )
            return

        chosen_ids = random.sample(list(members.keys()), 2)
        u1 = members[chosen_ids[0]]
        u2 = members[chosen_ids[1]]

        text = (
            "⚡ Mafia o'yini yakunlandi!\n\n"
            "Bugungi tasodifiy ajoyib juftlik (para): 🎉\n\n"
            f"👤 [{u1}](tg://user?id={chosen_ids[0]})  ❤️  👤 [{u2}](tg://user?id={chosen_ids[1]})\n\n"
            "O'yin uchun rahmat! 👍"
        )
        await message.answer(text, parse_mode="Markdown")

async def handle(request):
    return web.Response(text="Bot ishlamoqda!")

async def main():
    app = web.Application()
    app.router.add_get('/', handle)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, '0.0.0.0', int(os.environ.get("PORT", 10000)))
    asyncio.create_task(site.start())
    await dp.start_polling(bot)

if name == "main":
    asyncio.run(main())