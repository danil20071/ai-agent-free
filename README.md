# 🤖 AI Agent Free

Personal AI assistant in Telegram with local Ollama model.

## [Русский](#установка-на-русском) | [English](#installation) | [Українська](#встановлення)

---

## Установка на русском

### Возможности

- Чат с AI (контекст 50 последних сообщений)
- Веб-поиск через DuckDuckGo
- Анализ файлов (PDF, TXT, DOCX)
- Память между сессиями

### Шаг 1: Установите Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2
```

### Шаг 2: Настройте бота

```bash
cd ai-agent-free
cp .env.example .env
# Отредактируйте .env с вашим токеном
```

### Шаг 3: Установите зависимости

```bash
pip install -r requirements.txt
```

### Шаг 4: Запустите

```bash
python main.py
```

### Команды

- `/start` - Приветствие
- `/help` - Справка
- `/clear` - Очистить историю

---

## Installation

### Features

- AI chat (context of last 50 messages)
- Web search via DuckDuckGo
- File analysis (PDF, TXT, DOCX)
- Memory between sessions

### Step 1: Install Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2
```

### Step 2: Configure bot

```bash
cd ai-agent-free
cp .env.example .env
# Edit .env with your bot token
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run

```bash
python main.py
```

### Commands

- `/start` - Welcome message
- `/help` - Help
- `/clear` - Clear history

---

## Встановлення

### Можливості

- Чат з AI (контекст останніх 50 повідомлень)
- Веб-пошук через DuckDuckGo
- Аналіз файлів (PDF, TXT, DOCX)
- Пам'ять між сесіями

### Крок 1: Встановіть Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2
```

### Крок 2: Налаштуйте бота

```bash
cd ai-agent-free
cp .env.example .env
# Відредагуйте .env з вашим токеном
```

### Крок 3: Встановіть залежності

```bash
pip install -r requirements.txt
```

### Крок 4: Запустіть

```bash
python main.py
```

### Команди

- `/start` - Привітання
- `/help` - Допомога
- `/clear` - Очистити історію

---

## License

MIT
