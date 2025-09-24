# 🧪 Гайд по тестированию AI Agents Guide

Подробная инструкция по настройке, тестированию и использованию проекта AI Agents Guide.

## 📋 Оглавление

1. [Быстрый старт](#быстрый-старт)
2. [Настройка окружения](#настройка-окружения)
3. [Тестирование базового агента](#тестирование-базового-агента)
4. [Тестирование LLM абстракции](#тестирование-llm-абстракции)
5. [Примеры задач](#примеры-задач)
6. [Web дашборд](#web-дашборд)
7. [Устранение проблем](#устранение-проблем)

## 🚀 Быстрый старт

### 1. Клонирование и установка

```bash
# Клонируем репозиторий
git clone https://github.com/Sfnbinib/ai-agents-guide.git
cd ai-agents-guide

# Создаем виртуальное окружение
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# или .venv\Scripts\activate  # Windows

# Устанавливаем зависимости
pip install -r requirements.txt
```

### 2. Базовая проверка

```bash
# Проверяем что Python модули работают
python -c "import src.llm.factory; print('LLM модуль работает!')"

# Тестируем базовый агент
python agent.py --help
```

## ⚙️ Настройка окружения

### Переменные окружения

Создайте файл `.env` в корне проекта:

```bash
# Основные настройки
LLM_PROVIDER=ollama          # или "openai"
AGENT_TEMPERATURE=0.2

# Настройки Ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1        # или gemma2, mistral, etc.

# Настройки OpenAI (опционально)
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4o-mini

# Дополнительные
OLLAMA_URL=http://localhost:11434  # для совместимости
```

### Установка Ollama (если используете локальные модели)

```bash
# Установка Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Скачивание модели
ollama pull llama3.1
# или другие: gemma2, mistral, codellama

# Проверка что Ollama работает
curl http://localhost:11434/api/version
```

## 🤖 Тестирование базового агента

### Тест 1: Минимальный пример

```bash
# Запуск примера с dummy LLM
cd examples/minimal_agent
python run.py
```

**Ожидаемый результат:**
```
LLM ответ на: собери список шагов для настройки агента...
```

### Тест 2: Агент для обработки данных

Создайте тестовый CSV файл:

```bash
# Создаем тестовые данные
cat > test_data.csv << EOF
id,name,age,salary,department
1,Alice,25,50000,IT
2,Bob,30,60000,Finance
3,Charlie,35,,IT
4,Diana,28,55000,
5,Eve,32,65000,Finance
EOF
```

Тестируем агент:

```bash
# Автоматическая очистка
python agent.py test_data.csv

# С пользовательским запросом
python agent.py test_data.csv --request "заполни пропуски в salary медианой по department, удали строки без department"

# С анализом и сохранением
python agent.py test_data.csv --analyze --output cleaned_data.parquet
```

### Тест 3: Различные форматы данных

```bash
# Тестируем Excel файл
python agent.py test_data.xlsx --analyze

# Тестируем с выбором модели
python agent.py test_data.csv --model llama3.1 --request "переименуй колонки на английские"
```

## 🔧 Тестирование LLM абстракции

### Тест интеграции с Ollama

```python
# test_llm_integration.py
from src.llm.factory import get_llm_client
import os

# Устанавливаем провайдера
os.environ["LLM_PROVIDER"] = "ollama"

# Получаем клиент
client = get_llm_client()

# Тестируем текстовую генерацию
messages = [
    {"role": "user", "content": "Привет! Как дела?"}
]

try:
    response = client.generate(messages)
    print(f"✅ Текстовый ответ: {response[:100]}...")
except Exception as e:
    print(f"❌ Ошибка: {e}")

# Тестируем JSON генерацию
json_messages = [
    {"role": "user", "content": "Создай JSON объект с информацией о себе: имя, роль, возможности"}
]

try:
    json_response = client.generate_json(json_messages)
    print(f"✅ JSON ответ: {json_response}")
except Exception as e:
    print(f"❌ Ошибка JSON: {e}")
```

Запуск:
```bash
python test_llm_integration.py
```

### Тест переключения провайдеров

```bash
# Тест с Ollama
export LLM_PROVIDER=ollama
python test_llm_integration.py

# Тест с OpenAI (если настроен)
export LLM_PROVIDER=openai
export OPENAI_API_KEY=your_key
python test_llm_integration.py

# Тест fallback (если OpenAI недоступен)
export LLM_PROVIDER=openai
unset OPENAI_API_KEY
python test_llm_integration.py
```

## 📝 Примеры задач

### Задача 1: Очистка данных клиентов

```csv
# customers.csv
customer_id,name,email,phone,registration_date,status
1,John Doe,john@email.com,+1234567890,2023-01-15,active
2,Jane Smith,jane@email,555-0123,2023/02/20,ACTIVE
3,Bob Johnson,,+1-555-0124,2023-03-10,inactive
4,Alice Brown,alice@test.com,invalid_phone,2023-04-05,
5,Charlie Wilson,charlie@email.com,555.0125,2023-05-12,suspended
```

**Задание:**
```bash
python agent.py customers.csv --request "
1. Исправь email адреса (добавь .com где нужно)
2. Нормализуй телефоны в формат +1-XXX-XXXX  
3. Приведи даты к формату YYYY-MM-DD
4. Стандартизируй статусы (lowercase)
5. Заполни пустые статусы как 'unknown'
6. Удали строки с некорректными email
"
```

### Задача 2: Анализ продаж

```csv
# sales.csv
date,product,category,price,quantity,sales_rep
2023-01-15,Laptop,Electronics,999.99,2,Alice
2023-01-16,Mouse,Electronics,29.99,10,Bob
2023-01-17,Desk Chair,Furniture,199.99,1,Alice
2023-01-18,Keyboard,Electronics,79.99,5,Charlie
2023-01-19,Monitor,Electronics,299.99,3,Bob
```

**Задание:**
```bash
python agent.py sales.csv --analyze --request "
1. Добавь колонку total_amount (price * quantity)
2. Создай summary по категориям
3. Найди топ продавца по общей сумме
4. Добавь колонку month из даты
" --output sales_analyzed.xlsx
```

### Задача 3: Подготовка данных для ML

```csv
# ml_data.csv
feature1,feature2,feature3,target,category
1.5,2.3,missing,1,A
2.1,1.8,4.2,0,B
missing,3.1,2.7,1,A
3.2,missing,1.9,0,C
2.8,2.4,3.1,1,B
```

**Задание:**
```bash
python agent.py ml_data.csv --request "
1. Замени 'missing' на NaN
2. Заполни пропуски медианой для числовых колонок
3. Создай one-hot encoding для category
4. Нормализуй числовые features (0-1 scale)
5. Разбей на train/test 80/20
" --output ml_processed.parquet
```

## 📊 Web дашборд

### Запуск дашборда

```bash
# Переходим в web директорию
cd web

# Создаем отдельное окружение для web
python -m venv .venv
source .venv/bin/activate

# Устанавливаем зависимости для дашборда
pip install -r requirements.txt

# Подготавливаем данные
python -m src.data --download

# Обучаем модели
python -m src.train_reg
python -m src.train_clf

# Запускаем дашборд
streamlit run app.py
```

### Тестирование дашборда

1. **Overview** - проверьте отображение метрик
2. **ML Metrics** - убедитесь что модели обучены
3. **Business KPIs** - попробуйте изменить значения
4. **EDA** - проверьте графики и корреляции
5. **Experiments** - создайте тестовый эксперимент

## 🔍 Устранение проблем

### Ошибка: "Ollama not responding"

```bash
# Проверяем статус Ollama
ps aux | grep ollama

# Перезапускаем Ollama
ollama serve

# Проверяем доступность
curl http://localhost:11434/api/version
```

### Ошибка: "Module not found"

```bash
# Проверяем установку в правильное окружение
which python
pip list | grep pandas

# Переустанавливаем зависимости
pip install -r requirements.txt --force-reinstall
```

### Ошибка: "OpenAI API key not found"

```bash
# Проверяем переменные окружения
echo $OPENAI_API_KEY
echo $LLM_PROVIDER

# Переключаемся на Ollama
export LLM_PROVIDER=ollama
```

### Ошибка при чтении файлов

```bash
# Проверяем формат файла
file your_data.csv
head -5 your_data.csv

# Проверяем кодировку
python -c "
import pandas as pd
df = pd.read_csv('your_data.csv', encoding='utf-8')
print(df.head())
"
```

## 🎯 Чек-лист тестирования

- [ ] Установлены все зависимости
- [ ] Ollama запущен и отвечает
- [ ] Базовый агент работает
- [ ] LLM абстракция работает с Ollama
- [ ] Обработка CSV/Excel файлов работает
- [ ] JSON генерация работает
- [ ] Web дашборд запускается
- [ ] Все примеры задач выполняются
- [ ] Fallback с OpenAI на Ollama работает

## 🚀 Следующие шаги

1. **Добавьте свои инструменты** в агент
2. **Настройте дополнительные LLM провайдеры**
3. **Создайте свои примеры задач**
4. **Расширьте web дашборд** своими метриками
5. **Интегрируйте с внешними API**

Готово! Теперь у вас есть полная инструкция по тестированию проекта. 🎉
