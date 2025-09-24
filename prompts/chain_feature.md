# Feature Development Chain

## System Prompt
You are a senior SWE & Data/ML engineer. Think step-by-step.

## Usage Template
```
USER: Контекст: @README.md, @memory.md, @docs/spec_featureX.md
Задача: Реализовать Feature X.
Ограничения: см. @.cursor/rules/core.md

Шаг 1 — PLAN: предложи архитектуру, подпакеты, типы, схемы данных.
Шаг 2 — CONTRACTS: опиши сигнатуры функций/классов (без реализации).
Шаг 3 — IMPLEMENT: напиши код по контрактам (минимальными инкрементами).
Шаг 4 — TESTS: сгенерируй unit-тесты и фикстуры.
Шаг 5 — REVIEW: самопроверка + список рисков/уголков.
Шаг 6 — DOCS: обнови README фрагмент/usage.
```

## Step-by-Step Execution

### Шаг 1: PLAN (Архитектура)
- Проанализируй существующую структуру проекта
- Определи точки интеграции с текущим кодом
- Спроектируй новые компоненты и их взаимодействие
- Оцени влияние на производительность и совместимость

**Выходной формат:**
```
## Architecture Plan
- **New modules**: src/module_name/
- **Modified files**: list existing files to change
- **Dependencies**: new packages needed
- **Integration points**: how new feature connects
- **Data flow**: input → processing → output
```

### Шаг 2: CONTRACTS (Интерфейсы)
- Определи публичные API для новых классов/функций
- Специфицируй типы входных и выходных данных
- Опиши исключительные ситуации и их обработку
- Создай абстракции для расширяемости

**Выходной формат:**
```python
from typing import Protocol, TypeVar, Generic
from abc import ABC, abstractmethod

class FeatureInterface(Protocol):
    def method_name(self, param: Type) -> ReturnType:
        """Docstring with examples."""
        ...
```

### Шаг 3: IMPLEMENT (Реализация)
- Реализуй код по определенным контрактам
- Следуй принципам SOLID и DRY
- Добавь логирование и обработку ошибок
- Интегрируй с существующей конфигурацией

**Требования:**
- Type hints для всех функций
- Docstrings в NumPy стиле
- Валидация входных данных
- Graceful degradation при ошибках

### Шаг 4: TESTS (Тестирование)
- Unit тесты для каждой публичной функции
- Integration тесты для взаимодействия компонентов
- Edge cases и error handling scenarios
- Performance тесты при необходимости

**Структура тестов:**
```python
def test_feature_happy_path():
    """Test normal operation."""
    
def test_feature_edge_cases():
    """Test boundary conditions."""
    
def test_feature_error_handling():
    """Test error scenarios."""
```

### Шаг 5: REVIEW (Проверка)
**Чек-лист:**
- [ ] Код соответствует .cursor/rules/core.md
- [ ] Все функции покрыты тестами
- [ ] Нет магических чисел и глобального состояния
- [ ] Обработка ошибок реализована корректно
- [ ] Производительность приемлема
- [ ] Документация актуальна

**Список рисков:**
- Потенциальные проблемы производительности
- Возможные точки отказа
- Зависимости от внешних сервисов
- Проблемы совместимости

### Шаг 6: DOCS (Документация)
- Обнови README.md с примерами использования
- Добавь в memory.md принятые решения
- Создай technical spec в docs/
- Обнови PRACTICAL_GUIDE.md если нужно

## Example Usage

### Для добавления новой LLM поддержки:
```
Контекст: @README.md, @memory.md, @src/llm/base.py
Задача: Добавить поддержку Anthropic Claude API
Ограничения: @.cursor/rules/core.md

Следуй chain_feature.md шагам 1-6
```

### Для новой операции очистки данных:
```
Контекст: @1stmodel_Ai_agent.py, @memory.md
Задача: Добавить операцию regex_transform для текстовых полей
Ограничения: @.cursor/rules/core.md

Следуй chain_feature.md шагам 1-6
```

## Integration with Cursor
- Сохрани этот файл в `prompts/chain_feature.md`
- Используй @-references для подключения контекста
- Применяй для всех новых фич в проекте
- Обновляй template по мере эволюции проекта
