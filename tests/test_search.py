import pytest
from agent.search import WebSearch

def test_format_results():
    search = WebSearch()
    results = [
        {"title": "Test", "body": "Description", "href": "http://example.com"},
        {"title": "Test2", "body": "Desc2", "href": "http://example2.com"}
    ]
    formatted = search.format_results(results)
    assert "Test" in formatted
    assert "http://example.com" in formatted
