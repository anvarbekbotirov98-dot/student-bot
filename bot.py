import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from google import genai

TOKEN = os.getenv("BOT_TOKEN")
GEMINI_KEY = os.getenv("GEMINI_KEY")

client = genai.Client(api_key=GEMINI_KEY)

bot = Bot(token=TOKEN)
dp = Dispatcher()

async def send_long_message(message: Message, text: str):
    for i in range(0, len(text), 4000):
        await message.answer(text[i:i+4000])

@dp.message(CommandStart())
async def start_handler(message: Message):
    text = (
        "Salom! Men talabalar uchun yordamchi botman.\n\n"
        "Buyruqlar:\n"
        "/referat <mavzu> — referat yozib beraman\n"
        "/test <mavzu> — mavzu bo'yicha test tuzib beraman"
    )
    await message.answer(text)

@dp.message(Command("referat"))
async def referat_handler(message: Message):
    mavzu = message.text.replace("/referat", "").strip()
    if not mavzu:
        await message.answer("Mavzuni yozing: /referat Iqtisodiyot asoslari")
        return
    await message.answer("Referat tayyorlanmoqda, kuting...")
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=f"Quyidagi mavzuda o'zbek tilida referat yoz: {mavzu}"
    )
    await send_long_message(message, response.text)

@dp.message(Command("test"))
async def test_handler(message: Message):
    mavzu = message.text.replace("/test", "").strip()
    if not mavzu:
        await message.answer("Mavzuni yozing: /test Jahon tarixi")
        return
    await message.answer("Test tayyorlanmoqda, kuting...")
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=f"Quyidagi mavzuda o'zbek tilida 25 ta savoldan iborat test tuz, javob variantlari bilan (A, B, C, D) va har bir savol oxirida to'g'ri javobni ko'rsat: {mavzu}"
    )
    await send_long_message(message, response.text)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())