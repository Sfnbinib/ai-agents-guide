# Data Science & ML Specific Rules

## Data Science Best Practices

### Reproducibility First
- **Random seeds**: Always set `random_state=42` or equivalent
- **Environment isolation**: Use virtual environments and pin versions
- **Data versioning**: Track dataset versions and transformations
- **Experiment tracking**: Log all parameters, metrics, and artifacts

### Data Handling
```python
# Always validate data on load
def load_and_validate_data(path: Path) -> pd.DataFrame:
    """Load data with comprehensive validation."""
    df = pd.read_csv(path)
    
    # Schema validation
    assert set(REQUIRED_COLUMNS).issubset(df.columns)
    
    # Data quality checks
    assert df.shape[0] > 0, "Dataset is empty"
    assert df.duplicated().sum() == 0, "Duplicates found"
    
    return df

# Explicit data splits
def create_splits(df: pd.DataFrame, target_col: str, test_size: float = 0.2):
    """Create reproducible train/test splits."""
    return train_test_split(
        df.drop(target_col, axis=1), 
        df[target_col],
        test_size=test_size,
        random_state=42,
        stratify=df[target_col] if df[target_col].dtype == 'object' else None
    )
```

### Feature Engineering
- **No data leakage**: Features computed only from training data
- **Pipeline approach**: Use sklearn pipelines for preprocessing
- **Feature documentation**: Document each feature's business meaning
- **Temporal consistency**: Respect time ordering in time series

### Model Development
```python
# Standard model evaluation
def evaluate_model(model, X_test: pd.DataFrame, y_test: pd.Series) -> Dict[str, float]:
    """Comprehensive model evaluation."""
    y_pred = model.predict(X_test)
    
    if is_classification_task(y_test):
        return {
            'accuracy': accuracy_score(y_test, y_pred),
            'precision': precision_score(y_test, y_pred, average='weighted'),
            'recall': recall_score(y_test, y_pred, average='weighted'),
            'f1': f1_score(y_test, y_pred, average='weighted')
        }
    else:
        return {
            'mse': mean_squared_error(y_test, y_pred),
            'rmse': np.sqrt(mean_squared_error(y_test, y_pred)),
            'mae': mean_absolute_error(y_test, y_pred),
            'r2': r2_score(y_test, y_pred)
        }

# Cross-validation with proper strategy
def robust_cv_score(model, X, y, cv_strategy='stratified', n_splits=5):
    """Perform robust cross-validation."""
    if cv_strategy == 'time_series':
        cv = TimeSeriesSplit(n_splits=n_splits)
    elif cv_strategy == 'stratified':
        cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
    else:
        cv = KFold(n_splits=n_splits, shuffle=True, random_state=42)
    
    return cross_val_score(model, X, y, cv=cv, scoring='f1_weighted')
```

## AI Agents Specific Rules

### Agent Architecture
- **Stateless agents**: Avoid shared state between agent calls
- **Tool interfaces**: Use typed interfaces for all tools
- **Error boundaries**: Graceful degradation when tools fail
- **Observability**: Log all agent decisions and tool calls

### LLM Integration
```python
# Type-safe LLM interfaces
from typing import Protocol, List, Dict, Any

class LLMClient(Protocol):
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str: ...
    def generate_json(self, messages: List[Dict[str, str]], schema: Dict[str, Any] = None) -> Dict[str, Any]: ...

# Validation and fallbacks
def safe_llm_call(client: LLMClient, messages: List[Dict[str, str]], fallback_response: str = None) -> str:
    """Make LLM call with error handling."""
    try:
        response = client.generate(messages, temperature=0.2)
        if not response.strip():
            logger.warning("Empty LLM response")
            return fallback_response or "I need more information to help."
        return response
    except Exception as e:
        logger.error(f"LLM call failed: {e}")
        return fallback_response or "I encountered an error processing your request."
```

### Tool Development
```python
# Standard tool interface
from pydantic import BaseModel
from typing import Optional

class ToolResult(BaseModel):
    """Standard tool result format."""
    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None
    metadata: Dict[str, Any] = {}

def tool_wrapper(func):
    """Decorator for consistent tool error handling."""
    def wrapper(*args, **kwargs) -> ToolResult:
        try:
            result = func(*args, **kwargs)
            return ToolResult(success=True, data=result)
        except Exception as e:
            logger.error(f"Tool {func.__name__} failed: {e}")
            return ToolResult(success=False, error=str(e))
    return wrapper

@tool_wrapper
def data_analysis_tool(df: pd.DataFrame, analysis_type: str) -> Dict[str, Any]:
    """Analyze dataset and return insights."""
    if analysis_type == "summary":
        return {
            "shape": df.shape,
            "missing_values": df.isnull().sum().to_dict(),
            "dtypes": df.dtypes.to_dict()
        }
    # ... other analysis types
```

## Package-Specific Standards

### Pandas
```python
# Efficient operations
df = df.copy()  # Explicit copies to avoid SettingWithCopyWarning
df.loc[mask, 'column'] = value  # Use .loc for assignment

# Memory optimization
df = pd.read_csv(file, dtype={'id': 'category'})  # Specify dtypes
df = df.astype({'numeric_col': 'float32'})  # Downcast when appropriate

# Chain operations for readability
result = (df
    .query('status == "active"')
    .groupby('category')
    .agg({'value': ['sum', 'mean']})
    .round(2)
)
```

### Scikit-learn
```python
# Pipeline-first approach
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer

# Always use pipelines
preprocessor = ColumnTransformer([
    ('num', StandardScaler(), numeric_features),
    ('cat', OneHotEncoder(drop='first'), categorical_features)
])

model_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(random_state=42))
])

# Proper model persistence
import joblib
joblib.dump(model_pipeline, 'model.joblib')
```

### MLflow
```python
# Experiment tracking
import mlflow
import mlflow.sklearn

with mlflow.start_run():
    # Log parameters
    mlflow.log_params({
        'model_type': 'RandomForest',
        'n_estimators': 100,
        'random_state': 42
    })
    
    # Train model
    model.fit(X_train, y_train)
    
    # Log metrics
    predictions = model.predict(X_test)
    mlflow.log_metrics({
        'accuracy': accuracy_score(y_test, predictions),
        'f1': f1_score(y_test, predictions, average='weighted')
    })
    
    # Log model
    mlflow.sklearn.log_model(model, "model")
```

## Common Anti-Patterns to Avoid

### Data Leakage
```python
# BAD: Target leakage
df['target_mean'] = df.groupby('category')['target'].transform('mean')

# GOOD: Compute on training data only
train_means = X_train.groupby('category')['target'].mean()
X_train['target_mean'] = X_train['category'].map(train_means)
X_test['target_mean'] = X_test['category'].map(train_means).fillna(train_means.mean())
```

### Non-deterministic Code
```python
# BAD: No random seed
model = RandomForestClassifier()

# GOOD: Explicit randomness control
model = RandomForestClassifier(random_state=42)
np.random.seed(42)
random.seed(42)
```

### Hardcoded Values
```python
# BAD: Magic numbers
df = df[df['score'] > 0.7]

# GOOD: Named constants
SCORE_THRESHOLD = 0.7
df = df[df['score'] > SCORE_THRESHOLD]
```

## File Organization for ML Projects

```
project/
├── data/
│   ├── raw/              # Original immutable data
│   ├── processed/        # Cleaned data
│   └── features/         # Feature engineered data
├── src/
│   ├── data/            # Data loading and processing
│   ├── features/        # Feature engineering
│   ├── models/          # Model training and evaluation
│   └── agents/          # AI agent components
├── notebooks/           # Exploratory analysis
├── models/             # Trained model artifacts
├── reports/            # Generated analysis
└── tests/              # Test suite
```

## Testing for ML/Agents

### Data Tests
```python
def test_data_schema(df):
    """Test data conforms to expected schema."""
    expected_columns = ['feature1', 'feature2', 'target']
    assert all(col in df.columns for col in expected_columns)
    assert df['target'].dtype in ['int64', 'float64']

def test_no_data_leakage():
    """Test that future data doesn't leak into past."""
    # Implementation depends on specific data structure
    pass
```

### Model Tests
```python
def test_model_predictions():
    """Test model produces reasonable predictions."""
    model = load_model('model.joblib')
    sample_input = create_sample_input()
    
    prediction = model.predict(sample_input)
    assert prediction is not None
    assert 0 <= prediction <= 1  # For probability outputs
```

### Agent Tests
```python
def test_agent_tool_integration():
    """Test agent can call tools successfully."""
    agent = DataAnalysisAgent()
    result = agent.run("Analyze the sales data")
    
    assert result.success
    assert 'analysis' in result.data
```

## Documentation Standards

### Notebook Documentation
- Clear markdown cells explaining each analysis step
- Conclusions at the end of each section
- Parameters and assumptions explicitly stated
- Reproducible from top to bottom

### Model Documentation
```python
class ModelCard:
    """Document model performance and usage."""
    
    model_name: str
    model_type: str
    training_data: str
    performance_metrics: Dict[str, float]
    intended_use: str
    limitations: List[str]
    ethical_considerations: List[str]
```

Remember: ML and AI Agent code should be as rigorous as production systems!
