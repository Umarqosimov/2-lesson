from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
import asyncio
import wikipedia

API_TOKEN = "8479347115:AAHX0DCpwjDoNIUN96U_ZFPeo2WadscmGa4"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_message(message: types.Message):
    await message.answer("Salom! Bizning Echo botimizga xush kelibsiz 😊")

@dp.message(F.text)
async def wkipedia_message(message: types.Message):
    wikipedia.set_lang("uz")
    text = wikipedia.summary(message.text)
    await message.answer(text)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
