# ⚡ Quick Prompts - Готовые кирпичи

## 📚 Импорт и документация

### Подтянуть гайды из GitHub
```
Импортируй контент из docs/ и этого репо <ссылка/сабмодуль>, 
сделай конденсированный docs/guide.md с оглавлением. 
Ссылки на исходники оставь. 
Учти @.cursor/rules/core.md.

Структура:
1) Executive summary
2) Quick start (3-5 команд)
3) Detailed sections с ссылками
4) FAQ/troubleshooting
```

### Создать техническую документацию
```
Задача: создать docs/[component].md для @src/[module].py

1) API REFERENCE: публичные функции/классы с примерами
2) ARCHITECTURE: как компонент вписывается в проект
3) USAGE PATTERNS: типичные сценарии использования
4) CONFIGURATION: настройки и переменные окружения
5) TROUBLESHOOTING: частые проблемы и решения
```

### Обновить README после изменений
```
Контекст: @README.md, @memory.md, изменения в коде

1) SYNC: убери устаревшие части, добавь новые фичи
2) EXAMPLES: обнови примеры кода/команд
3) SETUP: проверь актуальность инструкций установки
4) STRUCTURE: отрази текущую архитектуру проекта
```

## 🧪 Тестирование

### Сгенерить тесты к функции
```
Вот функция foo(...) в @src/module.py
Напиши pytest-тесты: позитив/негатив/пограничные, фикстуры, параметризацию. 
Покрой не менее 90%.

Структура:
- test_foo_happy_path()
- test_foo_edge_cases() 
- test_foo_error_handling()
- test_foo_performance() (если критично)

Используй pytest fixtures для setup/teardown.
```

### Создать интеграционные тесты
```
Задача: тесты для взаимодействия компонентов @src/[module1].py и @src/[module2].py

1) SETUP: фикстуры для тестовых данных/моков
2) SCENARIOS: основные user journeys end-to-end
3) ERROR CASES: как система ведет себя при сбоях
4) PERFORMANCE: если есть SLA требования
```

### Добавить property-based тесты
```
Для функции @src/[module].py:function_name
Создай hypothesis-based тесты:

1) PROPERTIES: какие инварианты должны сохраняться
2) GENERATORS: генераторы для входных данных
3) EDGE STRATEGIES: специальные случаи (empty, large, unicode)
4) SHRINKING: минимальные failing examples
```

## 🔍 Code Review и рефакторинг

### Комплексное ревью кода
```
Сделай код-ревью для @src/[module].py: 
найди сложность/дубли/утечки, предложи рефакторинг. 
Затем перепиши проблемные куски (не патчами, а заново).

Чек-лист:
- Cyclomatic complexity >10
- Дублирование кода
- Нарушения SOLID принципов
- Потенциальные memory leaks
- Security vulnerabilities
- Performance bottlenecks
```

### Рефакторинг для читаемости
```
Контекст: @src/[module].py слишком сложный для понимания

1) EXTRACT: выдели небольшие функции с ясными именами
2) REORGANIZE: сгруппируй связанную логику
3) SIMPLIFY: убери unnecessary abstractions
4) DOCUMENT: добавь docstrings и комментарии к сложной логике
5) TEST: убедись что поведение не изменилось
```

### Legacy code modernization
```
Задача: модернизировать @src/legacy_module.py

Приоритеты:
1) TYPE HINTS: добавь аннотации типов
2) ERROR HANDLING: замени bare except на specific exceptions
3) LOGGING: замени print на proper logging
4) CONFIGURATION: вынеси hardcoded values в config
5) TESTS: добавь покрытие для критичной функциональности
```

## 🗃️ SQL и данные

### Оптимизация SQL запроса
```
Сначала короткий план и таблица источников → 
затем один корректный CTE-SQL → 
затем sanity checks: 2–3 запроса для проверок агрегатов и инвариантов.

Дано: [текущий запрос]
Цель: улучшить производительность/читаемость

1) ANALYSIS: explain plan, bottlenecks
2) REWRITE: оптимизированная версия
3) VALIDATION: результаты идентичны
4) MONITORING: как отслеживать производительность
```

### Создать ETL pipeline
```
Источник: [описание]
Назначение: [описание]
Требования: [частота, объем, SLA]

1) EXTRACT: подключение к источнику, batching
2) TRANSFORM: очистка, нормализация, валидация
3) LOAD: запись в target, handling conflicts
4) MONITORING: метрики, алерты, логирование
5) RECOVERY: как восстанавливаться после сбоев
```

### Data quality проверки
```
Для датасета @data/[source]:

1) PROFILING: статистики по колонкам, распределения
2) VALIDATION RULES: проверки на полноту, формат, диапазоны
3) ANOMALY DETECTION: выбросы, необычные паттерны
4) AUTOMATED TESTS: pytest для data quality
5) REPORTING: дашборд для мониторинга качества
```

## 🤖 Machine Learning

### ML pipeline скелет
```
Сгенерируй базовый pipeline: 
загрузка → профайлинг → feature store (простая вер.) → 
baseline модель → отчёт в reports/ → фиксация seed/версий. 
Потом напиши TODO, что добить.

Структура:
- data/raw/ → data/processed/
- src/features/ - feature engineering
- src/models/ - model training/evaluation  
- artifacts/ - trained models, metrics
- reports/ - analysis notebooks/html
```

### Model evaluation framework
```
Для модели @src/models/[model_name].py:

1) METRICS: подходящие метрики для задачи
2) VALIDATION: cross-validation strategy
3) BASELINE: простые модели для сравнения
4) BIAS DETECTION: fairness across groups
5) EXPLAINABILITY: feature importance, SHAP
6) MONITORING: как отслеживать degradation в production
```

### Feature engineering pipeline
```
Исходные данные: @data/raw/[dataset]
Цель: подготовить features для [task_type]

1) EDA: distributions, correlations, missing patterns
2) CLEANING: handling missing/outliers/duplicates
3) ENCODING: categorical → numerical transformations
4) SCALING: normalization/standardization strategies
5) SELECTION: feature importance, correlation filtering
6) VALIDATION: train/val/test splits без leakage
```

## 🔧 DevOps и автоматизация

### CI/CD pipeline setup
```
Проект: [описание]
Деплой: [staging/production environments]

1) LINTING: black, flake8, mypy в pre-commit
2) TESTING: pytest с coverage reporting
3) BUILD: Docker image creation
4) DEPLOY: [k8s/cloud provider] configuration
5) MONITORING: healthchecks, metrics collection
```

### Monitoring и алерты
```
Компонент: @src/[service].py

1) METRICS: какие показатели отслеживать
2) LOGGING: structured logging с correlation IDs
3) HEALTH CHECKS: endpoints для мониторинга
4) ALERTS: пороги для critical/warning уровней
5) DASHBOARDS: визуализация в Grafana/другом
```

### Database migration
```
Изменения: [описание schema changes]
База: [PostgreSQL/MySQL/другая]

1) MIGRATION SCRIPT: DDL изменения
2) DATA MIGRATION: если нужно перенести данные
3) ROLLBACK PLAN: как откатиться при проблемах
4) TESTING: на копии production данных
5) DEPLOYMENT: пошаговый план для production
```

## 🎯 Специализированные задачи

### API design
```
Сервис: [описание]
Клиенты: [кто будет использовать]

1) RESOURCES: REST endpoints structure
2) SCHEMAS: request/response models
3) AUTH: authentication/authorization strategy
4) ERRORS: error codes и handling
5) DOCS: OpenAPI specification
6) VERSIONING: strategy для backward compatibility
```

### Performance optimization
```
Проблема: [описание performance issue]
Метрики: [текущие показатели]

1) PROFILING: где тратится время/память
2) BOTTLENECKS: критичные места для оптимизации
3) SOLUTIONS: конкретные улучшения
4) MEASUREMENT: как измерять результат
5) MONITORING: ongoing performance tracking
```

### Security audit
```
Компонент: @src/[module].py
Threat model: [potential attacks]

1) INPUT VALIDATION: SQL injection, XSS protection
2) AUTHENTICATION: secure credential handling
3) AUTHORIZATION: access control implementation
4) DATA PROTECTION: encryption at rest/transit
5) AUDIT LOGGING: security events tracking
```

## 💡 Использование в Cursor

### Workflow с quick prompts:
1. **Выбери подходящий prompt** из категории
2. **Адаптируй под задачу** (замени [placeholders])
3. **Добавь @-references** для контекста
4. **Запусти в новом чате** с startup phrase
5. **Итерируй результат** при необходимости

### Кастомизация промптов:
- Сохраняй успешные варианты в проект
- Адаптируй под специфику команды/домена
- Добавляй новые категории при необходимости
- Версионируй изменения для отслеживания

**Принцип**: лучше 10 коротких сфокусированных промптов, чем один длинный универсальный!
