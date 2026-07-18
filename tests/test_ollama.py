import pytest
from agent.ollama_client import OllamaClient

def test_build_prompt():
    client = OllamaClient("http://localhost:11434", "llama3.2")
    messages = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi!"}
    ]
    prompt = client.build_prompt("What's up?", messages)
    assert len(prompt) == 4
    assert prompt[0]["role"] == "system"
    assert "Hello" in prompt[1]["content"]
    assert "What's up?" in prompt[3]["content"]
