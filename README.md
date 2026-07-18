# Telegram AI Agent

Личный AI-ассистент в Telegram с локальной моделью Ollama.

## Возможности

- Чат с AI (контекст 50 последних сообщений)
- Веб-поиск через DuckDuckGo
- Анализ файлов (PDF, TXT, DOCX)
- Память между сессиями

## Установка

### 1. Установите Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2
```

### 2. Настройте бота

```bash
cd telegram-ai-agent
cp .env.example .env
# Отредактируйте .env с вашим токеном
```

### 3. Установите зависимости

```bash
pip install -r requirements.txt
```

### 4. Запустите

```bash
python main.py
```

## Команды

- `/start` - Приветствие
- `/help` - Справка
- `/clear` - Очистить историю

## Использование

1. Напишите сообщение — AI ответит
2. Отправьте файл — AI проанализирует
3. Напишите "найди ..." — AI найдет в интернете
