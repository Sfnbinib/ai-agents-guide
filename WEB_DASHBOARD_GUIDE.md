# 🌐 Web Dashboard Guide

## 🚀 Быстрый запуск веб-интерфейса

### Предварительные требования
```bash
# Убедитесь что находитесь в корне проекта
cd ai-agents-guide

# Активируйте виртуальное окружение
source .venv/bin/activate  # Linux/Mac
# или .venv\Scripts\activate  # Windows

# Установите зависимости для web
cd web
pip install -r requirements.txt
```

### Запуск дашборда
```bash
# Из директории web/
streamlit run app.py

# Или из корня проекта
streamlit run web/app.py
```

**Результат:** Откроется браузер с адресом `http://localhost:8501`

## 🧰 Setup Panel Features

### One-Click Configuration
После запуска дашборда найдите раздел **"🧰 Setup (one-click)"**:

#### 1. Генерация тестовых данных
**Кнопка:** "➕ Сгенерировать тест-данные"
- Создает `data/clean/sales_clean.csv`
- Создает `data/dirty/sales_dirty.csv` (с проблемами форматирования)
- Создает `data/json/events_clean.jsonl` и `events_dirty.jsonl`
- Генерирует `data/clean/sales_clean.parquet`

#### 2. Настройка LLM провайдера
**Выбор:** Ollama или OpenAI
**Кнопка:** "💾 Применить провайдера"
- Создает или обновляет `.env` файл
- Настраивает соответствующие переменные окружения
- Готовит конфигурацию для агентов

#### 3. Запуск агента
**Кнопка:** "▶️ Запустить Data Analyst end-to-end"
- Демонстрирует полный workflow агента
- Показывает этапы обработки данных
- В будущем: интеграция с реальным оркестратором

## 🎬 Готовые сценарии

### Сценарий 1: Анализ продаж
**Что делает:**
1. Загружает sales данные (clean + dirty)
2. Очищает проблемные форматы
3. Рассчитывает дневную выручку
4. Генерирует KPI метрики

### Сценарий 2: Контроль качества данных
**Что делает:**
1. Анализирует форматы дат в dirty данных
2. Проверяет консистентность статусов
3. Создает рекомендации по исправлению
4. Генерирует план очистки

### Сценарий 3: ML Pipeline
**Что делает:**
1. EDA и профилирование данных
2. Feature engineering
3. Обучение baseline моделей
4. Оценка метрик и отчеты

## 📊 Разделы дашборда

### Overview
- Общие метрики проекта
- Статус компонентов
- Последние активности

### ML Metrics
- Метрики обученных моделей
- Performance tracking
- Model comparison

### Business KPIs
- Редактируемые бизнес-метрики
- Экспорт в Google Sheets
- Tracking прогресса

### EDA
- Exploratory Data Analysis
- Интерактивные графики
- Статистические insights

### Experiments
- Tracking ML экспериментов
- Comparison между runs
- Artifact management

### Agents
- Статус AI агентов
- Logs и мониторинг
- Конфигурация агентов

## 🔧 Troubleshooting

### Проблема: "Module not found"
```bash
# Убедитесь что находитесь в правильной директории
cd ai-agents-guide/web

# Проверьте что UI helpers доступны
python3 -c "import sys; sys.path.append('../src'); from ui_helpers import print_project_status; print('OK')"
```

### Проблема: "Port already in use"
```bash
# Запустите на другом порту
streamlit run app.py --server.port 8502

# Или остановите другие Streamlit процессы
pkill -f streamlit
```

### Проблема: UI helpers не работают
```bash
# Проверьте что ui_helpers.py существует
ls -la ../src/ui_helpers.py

# Проверьте импорт
python3 -c "import sys; sys.path.append('../src'); import ui_helpers; print('UI helpers work!')"
```

## 🎯 Использование в разработке

### Workflow для разработчиков:
1. **Запустите дашборд** для мониторинга
2. **Используйте Setup панель** для быстрой конфигурации
3. **Тестируйте сценарии** для валидации изменений
4. **Мониторьте KPI** при разработке новых фич

### Интеграция с agent разработкой:
- Дашборд показывает результаты работы агентов
- Setup панель упрощает конфигурацию
- Сценарии демонстрируют возможности
- Metrics помогают оптимизировать производительность

## 🚀 Production Deployment

### Для production использования:
```bash
# Установите production зависимости
pip install streamlit gunicorn

# Запуск с gunicorn для production
gunicorn -w 4 -b 0.0.0.0:8501 app:app
```

### Environment configuration:
```bash
# Production .env
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
```

**Результат:** Полнофункциональный веб-интерфейс для управления AI агентами и мониторинга проекта! 🎉
