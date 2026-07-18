import os
from PyPDF2 import PdfReader
from docx import Document

class FileHandler:
    SUPPORTED_TYPES = {"pdf", "txt", "docx"}

    def get_file_type(self, filename: str) -> str:
        ext = os.path.splitext(filename)[1].lower().lstrip(".")
        return ext if ext in self.SUPPORTED_TYPES else "unsupported"

    def extract_text(self, file_path: str, file_type: str) -> str:
        try:
            if file_type == "pdf":
                return self._extract_pdf(file_path)
            elif file_type == "txt":
                return self._extract_txt(file_path)
            elif file_type == "docx":
                return self._extract_docx(file_path)
            return "Неподдерживаемый формат"
        except Exception as e:
            return f"Ошибка чтения файла: {str(e)}"

    def _extract_pdf(self, path: str) -> str:
        reader = PdfReader(path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text[:5000]

    def _extract_txt(self, path: str) -> str:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()[:5000]

    def _extract_docx(self, path: str) -> str:
        doc = Document(path)
        text = "\n".join([p.text for p in doc.paragraphs])
        return text[:5000]
