class AgentCore:
    def __init__(self, ollama, memory, search, file_handler):
        self.ollama = ollama
        self.memory = memory
        self.search = search
        self.file_handler = file_handler

    def _detect_intent(self, message: str) -> str:
        lower = message.lower()
        search_keywords = ["найди", "поищи", "поиск", "найти", "search", "google"]
        if any(kw in lower for kw in search_keywords):
            return "search"
        return "chat"

    async def handle_message(self, user_id: int, message: str) -> str:
        await self.memory.add_message(user_id, "user", message)

        intent = self._detect_intent(message)

        if intent == "search":
            query = message
            for kw in ["найди", "поищи", "поиск", "найти", "search", "google"]:
                query = query.replace(kw, "").strip()
            results = self.search.search(query)
            search_context = self.search.format_results(results)
            response = await self.ollama.generate(
                f"На основе этих результатов поиска ответь на вопрос:\n{search_context}\n\nВопрос: {message}",
                []
            )
        else:
            history = await self.memory.get_messages(user_id)
            response = await self.ollama.generate(message, history)

        await self.memory.add_message(user_id, "assistant", response)
        return response

    async def handle_file(self, user_id: int, file_path: str, filename: str) -> str:
        file_type = self.file_handler.get_file_type(filename)
        if file_type == "unsupported":
            return "Этот формат файла не поддерживается. Отправьте PDF, TXT или DOCX."

        text = self.file_handler.extract_text(file_path, file_type)
        prompt = f"Проанализируй содержимое файла:\n\n{text}"

        history = await self.memory.get_messages(user_id)
        response = await self.ollama.generate(prompt, history)

        await self.memory.add_message(user_id, "assistant", response)
        return response

    async def clear_history(self, user_id: int):
        await self.memory.clear_messages(user_id)
