# 🚀 Быстрый старт AI Agents Guide

## ⚡ Мгновенное тестирование (без LLM)

```bash
# 1. Клонируем и переходим в проект
git clone https://github.com/Sfnbinib/ai-agents-guide.git
cd ai-agents-guide

# 2. Устанавливаем зависимости
pip install -r requirements.txt

# 3. Быстрый тест без LLM
python3 test_integration.py

# 4. Тестируем обработку данных
python3 agent.py sample_data.csv --request "удали строки с пустыми email" --analyze
```

## 🦙 Настройка Ollama (для полной функциональности)

### macOS
```bash
# Установка Ollama
brew install ollama

# Или через curl
curl -fsSL https://ollama.ai/install.sh | sh

# Запуск сервиса
ollama serve &

# Установка модели (выберите одну)
ollama pull llama3.2:3b          # Быстрая модель ~2GB
ollama pull qwen2.5:3b          # Альтернатива ~2GB  
ollama pull gemma2:2b           # Самая легкая ~1.5GB
```

### Linux
```bash
# Установка
curl -fsSL https://ollama.ai/install.sh | sh

# Запуск как сервис
sudo systemctl start ollama
sudo systemctl enable ollama

# Установка модели
ollama pull llama3.2:3b
```

### Windows
```bash
# Скачайте с https://ollama.ai/download
# Установите и запустите
# Затем в PowerShell:
ollama pull llama3.2:3b
```

## ✅ Проверка установки

```bash
# Проверяем что Ollama работает
curl http://localhost:11434/api/version

# Проверяем модели
curl http://localhost:11434/api/tags

# Тестируем чат
curl -X POST http://localhost:11434/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "model": "llama3.2:3b",
    "messages": [{"role": "user", "content": "Привет!"}],
    "stream": false
  }'
```

## 🧪 Полное тестирование

После установки Ollama:

```bash
# Устанавливаем переменные окружения
export LLM_PROVIDER=ollama
export OLLAMA_MODEL=llama3.2:3b

# Полный тест
python3 test_integration.py

# Тестируем агент с настоящим LLM
python3 agent.py sample_data.csv --request "очисти данные и исправь форматы"
```

## 📝 Примеры задач

### Задача 1: Быстрая очистка данных
```bash
python3 agent.py sample_data.csv --request "
- Исправь email адреса (добавь .com где отсутствует)
- Заполни пустые значения salary медианой
- Удали строки без department
- Стандартизируй status в lowercase
"
```

### Задача 2: Анализ и экспорт
```bash
python3 agent.py sample_data.csv --analyze --output cleaned_data.xlsx --request "
- Создай сводку по департаментам
- Добавь колонку с возрастными группами (<30, 30-40, >40)
- Рассчитай среднюю зарплату по группам
"
```

### Задача 3: Работа с Excel
```bash
# Создаем Excel файл из CSV
python3 -c "
import pandas as pd
df = pd.read_csv('sample_data.csv')
df.to_excel('sample_data.xlsx', index=False)
"

# Обрабатываем Excel
python3 agent.py sample_data.xlsx --request "нормализуй даты в формат YYYY-MM-DD"
```

## 🌐 Web дашборд

```bash
cd web
pip install -r requirements.txt
python3 -m src.data --download
python3 -m src.train_reg
streamlit run app.py
```

## 🔧 Устранение проблем

### "command not found: ollama"
```bash
# macOS - установка через Homebrew
brew install ollama

# Или прямая установка
curl -fsSL https://ollama.ai/install.sh | sh
```

### "Ollama not responding"
```bash
# Запуск Ollama
ollama serve

# Проверка в другом терминале
curl http://localhost:11434/api/version
```

### "model not found"
```bash
# Посмотреть доступные модели
ollama list

# Установить модель
ollama pull llama3.2:3b
```

### "Module not found"
```bash
# Убедитесь что в правильной директории
pwd
ls -la

# Переустановите зависимости
pip install -r requirements.txt --force-reinstall
```

## 🎯 Чек-лист готовности

- [ ] `python3 test_integration.py` - прошел
- [ ] `ollama serve` - запущен
- [ ] `ollama list` - показывает модель
- [ ] `python3 agent.py sample_data.csv` - работает
- [ ] `streamlit run web/app.py` - запускается

## 🚀 Следующие шаги

1. **Изучите код**: `src/llm/` - LLM абстракция
2. **Добавьте свои данные**: замените `sample_data.csv`
3. **Настройте модель**: поменяйте `OLLAMA_MODEL` в `.env`
4. **Расширьте агент**: добавьте свои инструменты в `1stmodel_Ai_agent.py`

Готово! 🎉
