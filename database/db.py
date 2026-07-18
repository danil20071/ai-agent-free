import aiosqlite
from config import MAX_CONTEXT_MESSAGES

class Database:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = None

    async def connect(self):
        self.conn = await aiosqlite.connect(self.db_path)
        await self._create_tables()

    async def _create_tables(self):
        await self.conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                role TEXT NOT NULL CHECK(role IN ('user', 'assistant')),
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await self.conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_messages_user_id ON messages(user_id)"
        )
        await self.conn.commit()

    async def add_message(self, user_id: int, role: str, content: str):
        await self.conn.execute(
            "INSERT INTO messages (user_id, role, content) VALUES (?, ?, ?)",
            (user_id, role, content)
        )
        await self.conn.commit()

    async def get_messages(self, user_id: int, limit: int = MAX_CONTEXT_MESSAGES):
        cursor = await self.conn.execute(
            "SELECT role, content FROM messages WHERE user_id = ? ORDER BY id DESC LIMIT ?",
            (user_id, limit)
        )
        rows = await cursor.fetchall()
        return [{"role": row[0], "content": row[1]} for row in reversed(rows)]

    async def clear_messages(self, user_id: int):
        await self.conn.execute(
            "DELETE FROM messages WHERE user_id = ?", (user_id,)
        )
        await self.conn.commit()

    async def close(self):
        if self.conn:
            await self.conn.close()
