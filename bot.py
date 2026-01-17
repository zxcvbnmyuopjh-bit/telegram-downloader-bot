import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import yt_dlp

TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("📥 أرسل رابط فيديو TikTok أو Instagram")

@dp.message()
async def downloader(message: types.Message):
    url = message.text.strip()

    if "tiktok.com" not in url and "instagram.com" not in url:
        await message.reply("❌ أرسل رابط TikTok أو Instagram فقط")
        return

    await message.reply("⏳ جاري التحميل...")

    ydl_opts = {
        "format": "best",
        "outtmpl": "video.%(ext)s",
        "quiet": True,
        "merge_output_format": "mp4",
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        await bot.send_video(
            chat_id=message.chat.id,
            video=types.FSInputFile("video.mp4")
        )

        os.remove("video.mp4")

    except:
        await message.reply("⚠️ فشل التحميل")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
