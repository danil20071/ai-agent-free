import aiohttp
from config import OLLAMA_BASE_URL, OLLAMA_MODEL

class OllamaClient:
    def __init__(self, base_url: str = OLLAMA_BASE_URL, model: str = OLLAMA_MODEL):
        self.base_url = base_url
        self.model = model
        self.session = None

    async def _ensure_session(self):
        if not self.session:
            self.session = aiohttp.ClientSession()

    def build_prompt(self, user_message: str, history: list[dict]) -> str:
        system_prompt = """Ты — личный AI-ассистент. Ты помогаешь с задачами, отвечаешь на вопросы, ищешь информацию и анализируешь файлы. Отвечай на русском языке, если пользователь пишет на русском."""

        messages = [{"role": "system", "content": system_prompt}]
        messages.extend(history)
        messages.append({"role": "user", "content": user_message})
        return messages

    async def generate(self, user_message: str, history: list[dict]) -> str:
        await self._ensure_session()
        messages = self.build_prompt(user_message, history)

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }

        async with self.session.post(f"{self.base_url}/api/chat", json=payload) as resp:
            if resp.status == 200:
                data = await resp.json()
                return data["message"]["content"]
            else:
                raise Exception(f"Ollama error: {resp.status}")

    async def close(self):
        if self.session:
            await self.session.close()
