# 🚀 Практический гайд по AI Agents Guide

**Полная настройка и эксплуатация от нуля до продакшена**

## 📋 Оглавление

1. [Предусловия (один раз)](#предусловия-один-раз)
2. [Тестовые данные](#тестовые-данные)
3. [Настройка окружения](#настройка-окружения)
4. [Тестирование агента](#тестирование-агента)
5. [Практические сценарии](#практические-сценарии)
6. [Устранение проблем](#устранение-проблем)

## 🔧 Предусловия (один раз)

### 1. Python окружение

```bash
# Проверьте версию Python (требуется 3.10+)
python3 --version

# Создайте виртуальное окружение
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# или .venv\Scripts\activate  # Windows

# Установите зависимости
pip install -r requirements.txt
```

### 2. Ollama (без OpenAI ключей)

```bash
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Запустите сервер
ollama serve &

# Скачайте модель
ollama pull llama3.1
# или более легкую: ollama pull llama3.2:3b
```

### 3. Конфигурация .env

Создайте файл `.env` в корне проекта:

```bash
# === LLM настройки ===
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
AGENT_TEMPERATURE=0.2
AGENT_MAX_TOKENS=500

# === Если есть OpenAI ===
# LLM_PROVIDER=openai
# OPENAI_API_KEY=your_key_here
# OPENAI_MODEL=gpt-4o-mini

# === Дополнительные настройки ===
CRON_EVERY_MIN=15
```

## 📊 Тестовые данные

Проект уже содержит готовые тестовые наборы:

### Структура данных

```
data/
├── clean/                  # Чистые данные
│   ├── sales_clean.csv     # Продажи (стандартный формат)
│   └── sales_clean.parquet # То же в Parquet
├── dirty/                  # "Сломанные" данные
│   ├── sales_dirty.csv     # Проблемы: ; разделитель, разные форматы дат
│   └── sales_cp1251.csv    # Кодировка CP1251
└── json/                   # JSON данные
    ├── events_clean.jsonl  # Чистые события
    └── events_dirty.jsonl  # Сломанная структура
```

### Генерация дополнительных форматов

```bash
# Создание Parquet из CSV
python3 scripts/make_parquet.py

# Создание файла в CP1251
python3 scripts/make_cp1251.py
```

## ⚙️ Настройка окружения

### Проверка готовности

```bash
# Быстрая проверка всех компонентов
python3 test_integration.py

# Ожидаемый результат:
# 🎯 Результат: 5/6 тестов прошли успешно
# ⚠️  Большинство тестов прошли. Проверьте проваленные тесты.
```

### Проверка Ollama

```bash
# Проверьте что сервер запущен
curl http://localhost:11434/api/version

# Проверьте доступные модели
curl http://localhost:11434/api/tags

# Если модели нет - скачайте
ollama pull llama3.1
```

## 🧪 Тестирование агента

### Базовое тестирование

```bash
# 1. Чистые данные (должно работать без проблем)
python3 agent.py data/clean/sales_clean.csv --analyze

# 2. Грязные данные (демо режим покажет план очистки)
python3 agent.py data/dirty/sales_dirty.csv --request "исправь форматы дат и чисел" --output clean_sales.xlsx

# 3. Тестирование с разными форматами
python3 agent.py data/clean/sales_clean.parquet --analyze
```

### Результаты тестирования

После успешного запуска будут созданы:

- `cleaned.csv` или `clean_sales.xlsx` - очищенные данные
- `report.txt` - аналитический отчет
- Вывод в консоли с планом обработки

## 🎯 Практические сценарии

### Сценарий 1: Исправление грязного CSV

**Проблема:** `data/dirty/sales_dirty.csv` содержит:
- `;` как разделитель вместо `,`
- Разные форматы дат: `2025/9/01`, `09-02-2025`, `2025.09.02`
- Нечисловые значения: `abc` в amount
- Пустые статусы
- Смешанный регистр: `PAID`, `PIPELINE`

**Запуск:**
```bash
python3 agent.py data/dirty/sales_dirty.csv \
  --request "нормализуй даты в ISO формат, исправь числовые поля, стандартизируй статусы" \
  --output fixed_sales.xlsx
```

**Ожидаемый результат:**
```json
{
  "plan": [
    {
      "op": "strip_whitespace",
      "columns": ["order_date", "status", "country"]
    },
    {
      "op": "parse_dates", 
      "columns": ["order_date"]
    },
    {
      "op": "to_lower",
      "columns": ["status"]
    },
    {
      "op": "fill_na",
      "params": {
        "amount": {"strategy": "constant", "value": 0},
        "status": {"strategy": "constant", "value": "unknown"}
      }
    }
  ],
  "explanation": "Демо режим - исправление форматов и пропусков"
}
```

### Сценарий 2: Работа с разными кодировками

**Проблема:** Файл `data/dirty/sales_cp1251.csv` в кодировке CP1251

**Тестирование:**
```bash
# Может потребоваться указание кодировки в коде агента
python3 agent.py data/dirty/sales_cp1251.csv --analyze
```

### Сценарий 3: Анализ временных рядов

**Для файла с временными метками:**
```bash
python3 agent.py data/json/events_clean.jsonl \
  --request "проанализируй временные паттерны событий" \
  --analyze
```

## 🔍 Режим "искусственно сломано"

### Тест устойчивости

1. **Переименуйте колонку в dirty CSV:**
```bash
# Измените status → order_status в sales_dirty.csv
sed 's/status/order_status/' data/dirty/sales_dirty.csv > data/dirty/sales_broken.csv

# Запустите агент
python3 agent.py data/dirty/sales_broken.csv --analyze
```

2. **Ожидаемое поведение агента:**
- Обнаружит отсутствие колонки `status`
- Найдет похожую колонку `order_status`
- Предложит маппинг в плане обработки
- Применит исправление в демо режиме

## 📈 Мониторинг и логи

### Проверка работы

```bash
# Просмотр созданных файлов
ls -la *.csv *.xlsx *.txt

# Проверка отчета
cat report.txt

# Просмотр очищенных данных
head cleaned.csv
```

### Логи выполнения

Агент выводит пошаговый прогресс:
```
[1/4] load: data/dirty/sales_dirty.csv
[2/4] plan with llama3.1 (offline via Ollama)
[3/4] apply cleaning steps
[4/4] basic analysis
```

## 🛠️ Устранение проблем

### Проблема: "Ollama недоступен"

**Симптомы:**
```
⚠️  Ollama недоступен на http://localhost:11434
   Запустите: ollama serve
```

**Решение:**
```bash
# Запустите Ollama сервер
ollama serve

# В другом терминале проверьте
curl http://localhost:11434/api/version
```

### Проблема: "Модель не найдена"

**Симптомы:**
```
⚠️  Модель 'llama3.1' не найдена на сервере
   Установите: ollama pull llama3.1
```

**Решение:**
```bash
# Скачайте модель
ollama pull llama3.1

# Или более легкую
ollama pull llama3.2:3b

# Обновите .env
echo "OLLAMA_MODEL=llama3.2:3b" >> .env
```

### Проблема: "Module not found"

**Симптомы:**
```
ModuleNotFoundError: No module named 'openpyxl'
```

**Решение:**
```bash
# Переустановите зависимости
pip install -r requirements.txt --force-reinstall

# Или конкретный пакет
pip install openpyxl pandas pyarrow
```

### Проблема: Неправильная кодировка

**Симптомы:** Кракозябры при чтении CP1251

**Решение:**
```python
# В коде агента можно добавить детекцию кодировки
import chardet

def detect_encoding(file_path):
    with open(file_path, 'rb') as f:
        result = chardet.detect(f.read())
    return result['encoding']
```

## 🎯 Чек-лист готовности

Перед началом работы убедитесь:

- [ ] Python 3.10+ установлен
- [ ] Виртуальное окружение активировано
- [ ] Зависимости установлены (`pip install -r requirements.txt`)
- [ ] Ollama запущен (`ollama serve`)
- [ ] Модель скачана (`ollama pull llama3.1`)
- [ ] `.env` файл создан с настройками
- [ ] Тестовые данные на месте (`data/` директории)
- [ ] Интеграционный тест проходит (`python3 test_integration.py`)

## 🚀 Следующие шаги

1. **Протестируйте на своих данных** - замените файлы в `data/` на реальные
2. **Настройте под задачи** - добавьте свои операции в `ALLOWED_OPS`
3. **Автоматизируйте** - настройте cron задачи для регулярной обработки
4. **Масштабируйте** - интегрируйте с вашими системами данных
5. **Мониторьте** - добавьте алерты и метрики

## 💡 Полезные команды

```bash
# Быстрый тест всех типов данных
python3 agent.py data/clean/sales_clean.csv
python3 agent.py data/dirty/sales_dirty.csv  
python3 agent.py data/json/events_clean.jsonl

# Генерация всех тестовых форматов
python3 scripts/make_parquet.py
python3 scripts/make_cp1251.py

# Полная проверка системы
python3 test_integration.py

# Очистка результатов
rm -f *.csv *.xlsx *.txt cleaned* clean_* report*
```

Готово! Система настроена и готова к эксплуатации! 🎉
