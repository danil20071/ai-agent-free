from duckduckgo_search import DDGS

class WebSearch:
    def __init__(self):
        self.ddgs = DDGS()

    def search(self, query: str, max_results: int = 3) -> list[dict]:
        try:
            results = list(self.ddgs.text(query, max_results=max_results))
            return results
        except Exception:
            return []

    def format_results(self, results: list[dict]) -> str:
        if not results:
            return "Результаты не найдены."

        formatted = "Результаты поиска:\n\n"
        for i, r in enumerate(results, 1):
            formatted += f"{i}. {r['title']}\n"
            formatted += f"   {r['body']}\n"
            formatted += f"   {r['href']}\n\n"
        return formatted
