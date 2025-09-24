# 🧪 Тестовые сценарии AI Agents Guide

## 📊 Обзор тестовых данных

Все тестовые файлы созданы для проверки различных аспектов работы агента:

### 1. Чистые данные (эталон)
- `data/clean/sales_clean.csv` - правильный формат, ISO даты, числовые значения
- `data/clean/sales_clean.parquet` - тот же набор в формате Parquet
- `data/json/events_clean.jsonl` - структурированные события

### 2. "Сломанные" данные (тестирование устойчивости)
- `data/dirty/sales_dirty.csv` - множественные проблемы форматирования
- `data/dirty/sales_cp1251.csv` - кодировка CP1251 с кириллицей
- `data/json/events_dirty.jsonl` - нарушенная JSON структура

## 🎯 Тестовые сценарии

### Сценарий 1: Базовая функциональность

**Цель:** Проверить работу агента с корректными данными

```bash
python3 agent.py data/clean/sales_clean.csv --analyze
```

**Ожидаемый результат:**
- ✅ Успешное чтение данных
- ✅ Минимальная обработка (только strip_whitespace)
- ✅ Генерация аналитического отчета
- ✅ Создание cleaned.csv и report.txt

### Сценарий 2: Обработка проблемных данных

**Цель:** Протестировать исправление типичных проблем

```bash
python3 agent.py data/dirty/sales_dirty.csv --request "исправь форматы и пропуски" --output fixed.xlsx
```

**Проблемы в файле:**
- `;` разделитель вместо `,`
- Даты: `2025/9/01`, `09-02-2025`, `2025.09.02`, `??`
- Числа: `1299,50` (запятая), `abc`, пустые значения
- Статусы: пустые, `PAID`/`PIPELINE` (разный регистр)

**Ожидаемый план агента:**
```json
{
  "plan": [
    {"op": "strip_whitespace", "columns": ["order_date", "status"]},
    {"op": "parse_dates", "columns": ["order_date"]},
    {"op": "to_lower", "columns": ["status"]},
    {"op": "fill_na", "params": {"amount": {"strategy": "constant", "value": 0}}}
  ]
}
```

### Сценарий 3: Множественные форматы

**Цель:** Проверить работу с разными типами файлов

```bash
# CSV
python3 agent.py data/clean/sales_clean.csv

# Parquet (генерируется скриптом)
python3 scripts/make_parquet.py
python3 agent.py data/clean/sales_clean.parquet

# JSONL
python3 agent.py data/json/events_clean.jsonl
```

### Сценарий 4: Кодировки

**Цель:** Тестирование работы с разными кодировками

```bash
# Генерируем файл в CP1251
python3 scripts/make_cp1251.py

# Тестируем обработку
python3 agent.py data/dirty/sales_cp1251.csv --analyze
```

### Сценарий 5: Режим "сломанной" схемы

**Цель:** Проверить адаптивность к изменениям структуры

```bash
# Переименовываем ключевую колонку
sed 's/status/order_status/' data/dirty/sales_dirty.csv > data/dirty/sales_schema_broken.csv

# Тестируем агент
python3 agent.py data/dirty/sales_schema_broken.csv --analyze
```

**Ожидаемое поведение:**
- Агент должен обнаружить отсутствие `status`
- Найти похожую колонку `order_status`
- Предложить маппинг в плане обработки

## ✅ Проверочные вопросы

После каждого сценария проверяйте:

1. **Агент запустился без критических ошибок?**
2. **Создался план обработки в JSON формате?**
3. **Созданы выходные файлы (cleaned.csv, report.txt)?**
4. **В консоли показан прогресс [1/4] → [2/4] → [3/4] → [4/4]?**
5. **В демо режиме показаны предупреждения об Ollama/модели?**

## 🚨 Критические тесты

### Тест устойчивости к отсутствию LLM

```bash
# Остановите Ollama
pkill ollama

# Запустите агент
python3 agent.py data/clean/sales_clean.csv

# Должен работать в демо режиме с предупреждениями
```

### Тест обработки некорректных данных

```bash
# Создайте файл с критическими ошибками
echo "полностью_сломанный_csv;без;заголовков" > data/dirty/broken.csv

# Тестируйте
python3 agent.py data/dirty/broken.csv --analyze
```

### Тест больших файлов

```bash
# Создайте большой файл (если нужно)
python3 -c "
import pandas as pd
import numpy as np

# Генерируем 10000 строк
data = {
    'id': range(10000),
    'value': np.random.randn(10000),
    'category': np.random.choice(['A', 'B', 'C'], 10000)
}
pd.DataFrame(data).to_csv('data/large_test.csv', index=False)
print('Создан large_test.csv')
"

# Тестируем производительность
time python3 agent.py data/large_test.csv --analyze
```

## 📈 Метрики успеха

**Базовые требования:**
- [ ] Все 6 сценариев выполняются без критических ошибок
- [ ] Демо режим работает при отсутствии LLM
- [ ] Интеграционный тест показывает 5/6 или 6/6 успехов
- [ ] Создаются корректные выходные файлы

**Продвинутые требования:**
- [ ] Обработка файлов до 1MB за <30 секунд
- [ ] Корректная работа с 5+ различными форматами дат
- [ ] Автоматическое исправление 80%+ типичных проблем данных
- [ ] Graceful fallback при любых ошибках LLM

## 🔧 Отладка проблем

### Если тест проваливается:

1. **Проверьте логи в консоли** - агент показывает подробный прогресс
2. **Проверьте созданные файлы** - `ls -la *.csv *.txt *.xlsx`
3. **Запустите интеграционный тест** - `python3 test_integration.py`
4. **Проверьте Ollama** - `curl http://localhost:11434/api/version`

### Логи для анализа:

```bash
# Сохранить полный лог
python3 agent.py data/dirty/sales_dirty.csv 2>&1 | tee debug.log

# Проверить созданные файлы
ls -la cleaned* report* *.xlsx

# Проверить содержимое отчета
cat report.txt
```

Все тестовые сценарии готовы для проверки работоспособности системы! 🎉
