import asyncio
import logging
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from bot import router
from bot.handlers import init_handlers
from agent.ollama_client import OllamaClient
from agent.search import WebSearch
from agent.file_handler import FileHandler
from database import Database
from config import TELEGRAM_BOT_TOKEN, DATABASE_PATH

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def main():
    if not TELEGRAM_BOT_TOKEN:
        logger.error("Missing TELEGRAM_BOT_TOKEN")
        return

    bot = Bot(token=TELEGRAM_BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher()

    db = Database(DATABASE_PATH)
    await db.connect()

    ollama = OllamaClient()
    search = WebSearch()
    file_handler = FileHandler()

    init_handlers(db, ollama, search, file_handler)

    dp.include_router(router)

    logger.info("Bot starting...")
    try:
        await dp.start_polling(bot)
    finally:
        await ollama.close()
        await db.close()
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
