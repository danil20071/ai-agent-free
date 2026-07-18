from os import getenv
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = getenv("TELEGRAM_BOT_TOKEN", "")
OLLAMA_BASE_URL = getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = getenv("OLLAMA_MODEL", "llama3.2")
DATABASE_PATH = getenv("DATABASE_PATH", "./data/agent.db")
MAX_CONTEXT_MESSAGES = 50
