import pytest
from unittest.mock import AsyncMock, MagicMock
from agent.core import AgentCore

@pytest.fixture
def mock_deps():
    return {
        "ollama": AsyncMock(),
        "memory": AsyncMock(),
        "search": MagicMock(),
        "file_handler": MagicMock()
    }

@pytest.mark.asyncio
async def test_handle_message_returns_response(mock_deps):
    mock_deps["memory"].get_messages.return_value = []
    mock_deps["ollama"].generate.return_value = "Hello!"

    agent = AgentCore(**mock_deps)
    response = await agent.handle_message(123, "Hi")

    assert response == "Hello!"
    mock_deps["memory"].add_message.assert_any_call(123, "user", "Hi")
    mock_deps["memory"].add_message.assert_any_call(123, "assistant", "Hello!")
