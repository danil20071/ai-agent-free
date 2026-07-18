import pytest
from agent.file_handler import FileHandler

def test_get_file_type():
    handler = FileHandler()
    assert handler.get_file_type("document.pdf") == "pdf"
    assert handler.get_file_type("notes.txt") == "txt"
    assert handler.get_file_type("report.docx") == "docx"
    assert handler.get_file_type("image.png") == "unsupported"
