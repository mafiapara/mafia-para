import os
import random
from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiohttp import web
import asyncio

# Sizning haqiqiy bot tokeningiz joylashtirildi va ortiqcha qavslar olib tashlandi
TOKEN = os.environ.get("BOT_TOKEN", "8203003241:AAF-F2NbjFHKO466sJBwS3m4MhyF_Pj2iPo")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Guruh a'zolarini eslab qolish uchun lug'at
group_members = {}

# 1. SHAXSIY XABARLAR (LICHKA) UCHUN /START BUYRUG'I
@dp.message(Command("start"))
async def send_welcome(message: types.Message):
    if message.chat.type == "private":
        await message.answer(
            f"👋 Assalomu alaykum, {message.from_user.full_name}!\n\n"
            "🤖 Men guruhlarda tasodifiy juftliklarni aniqlab beruvchi botman.\n\n"
            "⚙️ Botni ishlatish uchun meni biror guruhga qo'shing va admin qiling!"
        )

# 2. GURUHDA FAOL ARIZACHILARNI RO'YXATGA OLISH
@dp.message()
async def track_members(message: types.Message):
    if message.chat.type in ["group", "supergroup"]:
        chat_id = message.chat.id
        user_id = message.from_user.id
        user_name = message.from_user.full_name
        
        if chat_id not in group_members:
            group_members[chat_id] = {}
        
        group_members[chat_id][user_id] = user_name

    # Guruh ichida /para buyrug'i yozilganda
    if message.text and message.text.startswith("/para"):
        chat_id = message.chat.id
        if chat_id not in group_members or len(group_members[chat_id]) < 2:
            await message.answer("⚠ Guruhda juftlik aniqlash uchun kamida 2 ta faol a'zo bo'lishi kerak!")
            return
        
        chosen_ids = random.sample(list(group_members[chat_id].keys()), 2)
        u1 = group_members[chat_id][chosen_ids[0]]
        u2 = group_members[chat_id][chosen_ids[1]]
        
        text = (
            "🎲 Mafia o'yini yakunlandi!\n\n"
            f"✨ Bugungi tasodifiy ajoyib juftlik (para): 👥\n\n"
            f"👤 [{u1}](tg://user?id={chosen_ids[0]})  ❤  👤 [{u2}](tg://user?id={chosen_ids[1]})\n\n"
            "O'yin uchun rahmat! 🌲"
        )
        await message.answer(text, parse_mode=ParseMode.MARKDOWN)

# Render server uchun veb qism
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