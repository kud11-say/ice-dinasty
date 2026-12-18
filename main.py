import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from database.session import init_db
from handlers import start_reg, club_select, main_menu, admin
from services.logger_service import setup_logging

async def main() -> None:
    setup_logging()
    logging.info("Инициализация базы данных...")
    await init_db()

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start_reg.router)
    dp.include_router(club_select.router)
    dp.include_router(main_menu.router)
    dp.include_router(admin.router)

    logging.info("Бот «Айс-династия» (Beta v0.1) запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
