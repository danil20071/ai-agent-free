import os
import tempfile
from aiogram import Router, F
from aiogram.types import Message
from agent.core import AgentCore
from database import Database

router = Router()
agent: AgentCore = None
db: Database = None

def init_handlers(database: Database, ollama_client, search, file_handler):
    global agent, db
    db = database
    agent = AgentCore(ollama_client, database, search, file_handler)

@router.message(F.text == "/start")
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Я ваш личный AI-ассистент.\n\n"
        "Просто напишите мне сообщение, и я помогу.\n\n"
        "Команды:\n"
        "/start - Приветствие\n"
        "/help - Справка\n"
        "/clear - Очистить историю"
    )

@router.message(F.text == "/help")
async def cmd_help(message: Message):
    await message.answer(
        "Как пользоваться:\n\n"
        "1. Напишите сообщение — я отвечу\n"
        "2. Отправьте файл (PDF/TXT/DOCX) — я проанализирую\n"
        "3. Напишите 'найди ...' — я поищу в интернете\n\n"
        "Команды:\n"
        "/start - Приветствие\n"
        "/help - Эта справка\n"
        "/clear - Очистить историю диалога"
    )

@router.message(F.text == "/clear")
async def cmd_clear(message: Message):
    await agent.clear_history(message.from_user.id)
    await message.answer("История очищена.")

@router.message(F.document)
async def handle_document(message: Message):
    file_info = await message.bot.get_file(message.document.file_id)
    file_path = file_info.file_path

    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(message.document.file_name)[1]) as tmp:
        await message.bot.download_file(file_path, tmp.name)
        response = await agent.handle_file(
            message.from_user.id,
            tmp.name,
            message.document.file_name
        )
        os.unlink(tmp.name)

    await message.answer(response)

@router.message(F.text)
async def handle_message(message: Message):
    response = await agent.handle_message(message.from_user.id, message.text)
    await message.answer(response)
