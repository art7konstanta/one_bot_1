# импорт асинхронной библиотеки, логирования и операционной
import os
import asyncio
import logging

# импорт защиты токена
from dotenv import load_dotenv
# импорт необходимых функций из библиотеки
from aiogram import Bot, Dispatcher

# подключение хендлеров через объединенные файлы
from henle_keyboard import router

# подключение логирования
logging.basicConfig(level=logging.INFO)
# подключение защиты
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
# присваивание боту его токена
bot = Bot(token=BOT_TOKEN)
# подключение диспетчера
dp = Dispatcher()



# подключение необходимых роутеров
async def main():
    dp.include_router(router)


    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

# запуск асинхронной программы
if __name__ == '__main__':
    asyncio.run(main())


