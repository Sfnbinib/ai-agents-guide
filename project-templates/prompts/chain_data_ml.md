# Data Science & ML Development Chain

## System Prompt
Senior DS/ML engineer. Be explicit about data leaks & reproducibility.

## Full ML Project Chain

```
USER: Задача: [описание ML задачи]
Данные: @data/[source]
Контекст: @.cursor/rules/data-ml.md, @memory.md

Выполни полный ML pipeline по следующим этапам:

1) DATA PLAN: источники, схемы, валидации, каталоги (data/raw|proc|feat).
2) EDA NOTES: список гипотез + какие графики/таблицы.
3) FEATS: pipeline фич, целевая утечка — как избегаем.
4) MODELING: базовые модели, метрики, baseline + улучшения.
5) EVAL: кросс-валидация, ошибки, fairness, профилирование.
6) ARTIFACTS: что сохраняем, как логируем, версия датасета.
```

## Step-by-Step Execution

### 1. DATA PLAN (Планирование данных)

**Цель**: Понять структуру данных и создать воспроизводимый процесс

**Вопросы для анализа:**
- Какие источники данных? (файлы, API, БД)
- Какова схема данных? (типы, ограничения, связи)
- Как обеспечить версионирование данных?
- Какие валидации нужны на каждом этапе?

**Выходной формат:**
```python
# data/schema.py
from pydantic import BaseModel, validator
from typing import Optional, List
from datetime import datetime

class RawDataSchema(BaseModel):
    """Schema for raw input data."""
    id: int
    feature_1: float
    feature_2: Optional[str]
    target: Optional[float]
    created_at: datetime
    
    @validator('feature_1')
    def validate_feature_1(cls, v):
        if v < 0:
            raise ValueError('feature_1 must be non-negative')
        return v

# data/validation.py
def validate_data_quality(df: pd.DataFrame) -> Dict[str, Any]:
    """Validate data quality and return report."""
    return {
        'missing_rate': df.isnull().sum() / len(df),
        'duplicates': df.duplicated().sum(),
        'outliers': detect_outliers(df),
        'schema_compliance': validate_schema(df)
    }
```

**Структура каталогов:**
```
data/
├── raw/              # Исходные данные (неизменяемые)
├── processed/        # Очищенные данные
├── features/         # Подготовленные признаки
├── external/         # Внешние источники
└── interim/          # Промежуточные результаты
```

### 2. EDA NOTES (Исследовательский анализ)

**Цель**: Понять данные и сформулировать гипотезы

**Обязательные гипотезы:**
- Какие признаки наиболее информативны?
- Есть ли сезонности/тренды во времени?
- Какие outliers и почему они возникают?
- Как распределен target variable?
- Есть ли class imbalance?

**Стандартные визуализации:**
```python
# notebooks/01_eda.ipynb structure
def generate_eda_report(df: pd.DataFrame) -> None:
    """Generate comprehensive EDA report."""
    
    # 1. Data overview
    display_data_overview(df)
    
    # 2. Missing values heatmap
    plot_missing_values(df)
    
    # 3. Distributions of numerical features
    plot_distributions(df.select_dtypes(include=[np.number]))
    
    # 4. Categorical features analysis
    plot_categorical_analysis(df.select_dtypes(include=['object']))
    
    # 5. Correlation matrix
    plot_correlation_matrix(df)
    
    # 6. Target analysis
    analyze_target_variable(df, target_col='target')
    
    # 7. Time series patterns (if applicable)
    if 'date' in df.columns:
        plot_time_series_patterns(df)
```

**Документация гипотез:**
```markdown
## EDA Findings

### Гипотеза 1: Feature X коррелирует с target
- **Наблюдение**: correlation = 0.75
- **Проверка**: scatter plot показывает линейную зависимость
- **Вывод**: включить в модель как есть

### Гипотеза 2: Есть seasonality в данных
- **Наблюдение**: пики каждые 7 дней
- **Проверка**: FFT analysis подтверждает недельную периодичность  
- **Вывод**: добавить день недели как feature
```

### 3. FEATURES (Feature Engineering)

**Цель**: Создать информативные признаки без data leakage

**Anti-leakage чек-лист:**
- [ ] Временные признаки созданы только из прошлых данных
- [ ] Target-based features исключены
- [ ] Future information не используется
- [ ] Валидация проводится на временном split

**Feature pipeline:**
```python
# src/features/engineering.py
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

class FeaturePipeline:
    """Reproducible feature engineering pipeline."""
    
    def __init__(self):
        self.preprocessor = self._build_preprocessor()
        self.feature_names_ = None
        
    def _build_preprocessor(self) -> ColumnTransformer:
        """Build preprocessing pipeline."""
        numeric_features = ['feature_1', 'feature_2']
        categorical_features = ['category_a', 'category_b']
        
        numeric_transformer = Pipeline([
            ('scaler', StandardScaler())
        ])
        
        categorical_transformer = Pipeline([
            ('onehot', OneHotEncoder(drop='first', sparse_output=False))
        ])
        
        return ColumnTransformer([
            ('num', numeric_transformer, numeric_features),
            ('cat', categorical_transformer, categorical_features)
        ])
    
    def fit(self, X: pd.DataFrame, y: pd.Series = None):
        """Fit feature pipeline."""
        self.preprocessor.fit(X, y)
        self.feature_names_ = self._get_feature_names()
        return self
    
    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """Transform features."""
        X_transformed = self.preprocessor.transform(X)
        return pd.DataFrame(X_transformed, columns=self.feature_names_)
    
    def _get_feature_names(self) -> List[str]:
        """Get feature names after transformation."""
        # Implementation depends on sklearn version
        pass
```

**Temporal validation:**
```python
def temporal_split(df: pd.DataFrame, date_col: str, test_size: float = 0.2):
    """Split data temporally to prevent leakage."""
    df_sorted = df.sort_values(date_col)
    split_idx = int(len(df_sorted) * (1 - test_size))
    
    train = df_sorted.iloc[:split_idx]
    test = df_sorted.iloc[split_idx:]
    
    return train, test
```

### 4. MODELING (Моделирование)

**Цель**: Построить baseline и улучшенные модели

**Baseline модели:**
```python
# src/models/baseline.py
from sklearn.dummy import DummyRegressor, DummyClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier

class BaselineModels:
    """Collection of baseline models."""
    
    def __init__(self, task_type: str):
        self.task_type = task_type
        self.models = self._get_baseline_models()
    
    def _get_baseline_models(self) -> Dict[str, Any]:
        """Get appropriate baseline models."""
        if self.task_type == 'regression':
            return {
                'dummy': DummyRegressor(strategy='mean'),
                'linear': LinearRegression(),
                'rf': RandomForestRegressor(n_estimators=100, random_state=42)
            }
        else:  # classification
            return {
                'dummy': DummyClassifier(strategy='most_frequent'),
                'logistic': LogisticRegression(random_state=42),
                'rf': RandomForestClassifier(n_estimators=100, random_state=42)
            }
    
    def evaluate_all(self, X_train, X_test, y_train, y_test) -> pd.DataFrame:
        """Evaluate all baseline models."""
        results = []
        
        for name, model in self.models.items():
            model.fit(X_train, y_train)
            predictions = model.predict(X_test)
            
            metrics = calculate_metrics(y_test, predictions, self.task_type)
            metrics['model'] = name
            results.append(metrics)
        
        return pd.DataFrame(results)
```

**Продвинутые модели:**
```python
# src/models/advanced.py
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import GridSearchCV
import optuna

class AdvancedModeling:
    """Advanced modeling with hyperparameter tuning."""
    
    def __init__(self, task_type: str):
        self.task_type = task_type
        self.best_model = None
        self.best_params = None
    
    def optimize_hyperparameters(self, X_train, y_train, cv=5):
        """Optimize hyperparameters with Optuna."""
        
        def objective(trial):
            params = {
                'n_estimators': trial.suggest_int('n_estimators', 50, 300),
                'learning_rate': trial.suggest_float('learning_rate', 0.01, 0.3),
                'max_depth': trial.suggest_int('max_depth', 3, 10)
            }
            
            model = GradientBoostingRegressor(**params, random_state=42)
            
            # Cross-validation
            scores = cross_val_score(model, X_train, y_train, cv=cv, 
                                   scoring='neg_mean_squared_error')
            return scores.mean()
        
        study = optuna.create_study(direction='maximize')
        study.optimize(objective, n_trials=100)
        
        self.best_params = study.best_params
        self.best_model = GradientBoostingRegressor(**self.best_params, random_state=42)
        self.best_model.fit(X_train, y_train)
        
        return study
```

### 5. EVAL (Оценка модели)

**Цель**: Комплексная оценка качества модели

**Метрики для разных задач:**
```python
# src/evaluation/metrics.py
def calculate_comprehensive_metrics(y_true, y_pred, task_type: str) -> Dict[str, float]:
    """Calculate comprehensive metrics based on task type."""
    
    if task_type == 'regression':
        return {
            'mse': mean_squared_error(y_true, y_pred),
            'rmse': np.sqrt(mean_squared_error(y_true, y_pred)),
            'mae': mean_absolute_error(y_true, y_pred),
            'r2': r2_score(y_true, y_pred),
            'mape': mean_absolute_percentage_error(y_true, y_pred)
        }
    
    elif task_type == 'binary_classification':
        y_pred_proba = y_pred if len(y_pred.shape) > 1 else None
        
        metrics = {
            'accuracy': accuracy_score(y_true, y_pred),
            'precision': precision_score(y_true, y_pred),
            'recall': recall_score(y_true, y_pred),
            'f1': f1_score(y_true, y_pred),
            'auc': roc_auc_score(y_true, y_pred_proba) if y_pred_proba is not None else None
        }
        
        return {k: v for k, v in metrics.items() if v is not None}
```

**Fairness evaluation:**
```python
# src/evaluation/fairness.py
def evaluate_fairness(y_true, y_pred, sensitive_attribute, task_type: str):
    """Evaluate model fairness across groups."""
    
    fairness_metrics = {}
    
    for group in sensitive_attribute.unique():
        mask = sensitive_attribute == group
        group_metrics = calculate_comprehensive_metrics(
            y_true[mask], y_pred[mask], task_type
        )
        fairness_metrics[f'group_{group}'] = group_metrics
    
    # Calculate disparate impact
    if task_type == 'binary_classification':
        fairness_metrics['disparate_impact'] = calculate_disparate_impact(
            y_pred, sensitive_attribute
        )
    
    return fairness_metrics
```

**Cross-validation:**
```python
# src/evaluation/validation.py
def robust_cross_validation(model, X, y, cv_strategy='time_series', n_splits=5):
    """Perform robust cross-validation."""
    
    if cv_strategy == 'time_series':
        cv = TimeSeriesSplit(n_splits=n_splits)
    elif cv_strategy == 'stratified':
        cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
    else:
        cv = KFold(n_splits=n_splits, shuffle=True, random_state=42)
    
    scores = cross_validate(
        model, X, y, cv=cv,
        scoring=['accuracy', 'precision', 'recall', 'f1'],
        return_train_score=True
    )
    
    return {
        'test_scores': {metric: scores[f'test_{metric}'] for metric in ['accuracy', 'precision', 'recall', 'f1']},
        'train_scores': {metric: scores[f'train_{metric}'] for metric in ['accuracy', 'precision', 'recall', 'f1']},
        'overfitting_check': check_overfitting(scores)
    }
```

### 6. ARTIFACTS (Артефакты)

**Цель**: Сохранить все необходимое для воспроизводства

**Model artifacts:**
```python
# src/models/artifacts.py
import joblib
import json
from datetime import datetime
from pathlib import Path

class ModelArtifacts:
    """Manage model artifacts and metadata."""
    
    def __init__(self, experiment_name: str):
        self.experiment_name = experiment_name
        self.artifacts_dir = Path('artifacts') / experiment_name
        self.artifacts_dir.mkdir(parents=True, exist_ok=True)
    
    def save_model(self, model, feature_pipeline, metadata: Dict[str, Any]):
        """Save model with full metadata."""
        
        # Save model
        model_path = self.artifacts_dir / 'model.joblib'
        joblib.dump(model, model_path)
        
        # Save feature pipeline
        pipeline_path = self.artifacts_dir / 'feature_pipeline.joblib'
        joblib.dump(feature_pipeline, pipeline_path)
        
        # Save metadata
        metadata.update({
            'created_at': datetime.now().isoformat(),
            'model_path': str(model_path),
            'pipeline_path': str(pipeline_path)
        })
        
        metadata_path = self.artifacts_dir / 'metadata.json'
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
    
    def save_metrics(self, metrics: Dict[str, Any]):
        """Save evaluation metrics."""
        metrics_path = self.artifacts_dir / 'metrics.json'
        with open(metrics_path, 'w') as f:
            json.dump(metrics, f, indent=2)
    
    def save_predictions(self, y_true, y_pred, dataset_name='test'):
        """Save predictions for analysis."""
        predictions_df = pd.DataFrame({
            'y_true': y_true,
            'y_pred': y_pred,
            'residuals': y_true - y_pred if len(y_true) == len(y_pred) else None
        })
        
        predictions_path = self.artifacts_dir / f'predictions_{dataset_name}.csv'
        predictions_df.to_csv(predictions_path, index=False)
```

**Experiment tracking:**
```python
# src/experiment/tracking.py
import mlflow
import mlflow.sklearn

class ExperimentTracker:
    """Track experiments with MLflow."""
    
    def __init__(self, experiment_name: str):
        mlflow.set_experiment(experiment_name)
    
    def log_experiment(self, model, metrics, params, artifacts_dir):
        """Log complete experiment."""
        
        with mlflow.start_run():
            # Log parameters
            mlflow.log_params(params)
            
            # Log metrics
            mlflow.log_metrics(metrics)
            
            # Log model
            mlflow.sklearn.log_model(model, "model")
            
            # Log artifacts
            mlflow.log_artifacts(artifacts_dir)
```

## Quality Checklist

### Обязательные проверки перед финализацией:

- [ ] **Reproducibility**: Все random seeds зафиксированы
- [ ] **Data Leakage**: Временные splits, нет future information
- [ ] **Validation**: Cross-validation с правильной стратегией
- [ ] **Metrics**: Подходящие метрики для бизнес-задачи
- [ ] **Fairness**: Проверка на bias по важным группам
- [ ] **Documentation**: Все решения задокументированы
- [ ] **Artifacts**: Модель, pipeline, метрики сохранены
- [ ] **Version Control**: Код и данные под версионированием

### Документация решений:
```markdown
## ML Experiment Log

### Experiment: [название]
### Date: [дата]
### Objective: [бизнес-цель]

#### Data
- Source: [источник данных]
- Size: [размер датасета]
- Features: [количество признаков]
- Target: [описание target variable]

#### Approach
- Algorithm: [выбранный алгоритм и почему]
- Validation: [стратегия валидации]
- Metrics: [основные метрики и почему]

#### Results
- Best Model: [лучшая модель]
- Performance: [ключевые метрики]
- Business Impact: [влияние на бизнес]

#### Next Steps
- [ ] Проблемы для решения
- [ ] Направления улучшения
- [ ] Production readiness checklist
```
