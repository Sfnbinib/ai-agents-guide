# AI Agents Guide

Практический гайд по созданию и настройке AI-агентов: от базовой архитектуры и инструментов до лучшей практики, безопасности и деплоя. Позже добавим витрину/дашборд для демонстрации агентов.

## Структура

- `src/` — исходный код будущих утилит/библиотек
- `examples/` — минимальные примеры агентов и сценариев
- `docs/` — руководства, схемы, чеклисты
- `web/` — будущая страница-дашборд (витрина)
- `tests/` — автотесты

## Быстрый старт (план)

1. Установить Python 3.10+ и создать виртуальное окружение
2. Установить зависимости из `pyproject.toml`
3. Запустить минимальный пример агента из `examples/`

Полные инструкции добавим по мере развития проекта.

## Лицензия

См. `LICENSE`.

## Установка

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск

- Авто-очистка по умолчанию:
```bash
python agent.py data.csv
```

- С пользовательским запросом:
```bash
python agent.py data.csv --request "переименуй 'Order Date'→order_date, распарси даты, удали дубликаты по id, заполни NA в price медианой"
```

- Аналитика и вывод в Parquet + выбор модели:
```bash
python agent.py sales.xlsx --analyze --output sales_clean.parquet --model deepseek-r1:8b
```

## Bioptic-style Dashboard

Интерактивный дашборд с ML-метриками, бизнес-KPI и EDA в стиле Weights & Biases.

### Запуск дашборда

```bash
# Перейти в web директорию
cd web

# Создать окружение для дашборда
python -m venv .venv && source .venv/bin/activate

# Установить зависимости
pip install -r requirements.txt

# 1) Скачать данные
python -m src.data --download

# 2) Обучить модели (регрессия и классификация)
python -m src.train_reg
python -m src.train_clf

# 3) Запустить Streamlit UI
streamlit run app.py
```

### Что внутри дашборда

- **Overview** — ключевые метрики и тренды
- **ML Metrics** — RMSE, F1, Confusion Matrix, время обучения
- **Business KPIs** — редактируемые KPI (hours saved, publications processed)
- **EDA** — гистограммы, корреляции, scatter plots
- **Experiments** — локальный wandb-like трекинг экспериментов
- **Agents** — интеграция с AI агентами (coming soon)
