import pytest
import asyncio
from database.db import Database

@pytest.mark.asyncio
async def test_add_and_get_messages():
    db = Database(":memory:")
    await db.connect()
    try:
        await db.add_message(123, "user", "Hello")
        await db.add_message(123, "assistant", "Hi there!")
        messages = await db.get_messages(123)
        assert len(messages) == 2
        assert messages[0]["role"] == "user"
        assert messages[1]["role"] == "assistant"
    finally:
        await db.close()

@pytest.mark.asyncio
async def test_clear_messages():
    db = Database(":memory:")
    await db.connect()
    try:
        await db.add_message(123, "user", "Test")
        await db.clear_messages(123)
        messages = await db.get_messages(123)
        assert len(messages) == 0
    finally:
        await db.close()
