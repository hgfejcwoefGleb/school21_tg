import asyncio
import logging

from dotenv import load_dotenv
import os

from aiogram import Bot, Dispatcher
from handlers.basic_handlers import basic_router
from handlers.media_handlers import media_router
from handlers.menu_handlers import menu_router

load_dotenv()

# ВАЖНО! Вставьте сюда ваш токен, полученный от @BotFather
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Включаем логирование, чтобы не пропустить важные сообщения
logging.basicConfig(level=logging.INFO)

# Объект бота
bot = Bot(token=BOT_TOKEN)
# Диспетчер
dp = Dispatcher()



# Запуск процесса поллинга новых апдейтов
async def main():
    # Удаляем вебхук и пропускаем накопившиеся входящие сообщения
    dp.include_router(menu_router)
    dp.include_router(media_router)
    dp.include_router(basic_router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())