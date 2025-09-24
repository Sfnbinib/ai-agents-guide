# Python-Specific Rules

## Code Style & Formatting
- Follow PEP 8 strictly
- Use Black for formatting (line length: 88)
- Use isort for import organization
- Maximum function complexity: 10 (cyclomatic)

## Type Annotations
```python
from typing import List, Dict, Optional, Union, Protocol
from dataclasses import dataclass
from pathlib import Path

# Always annotate function signatures
def process_data(
    input_file: Path,
    config: Dict[str, Any],
    output_format: Optional[str] = None
) -> List[Dict[str, Union[str, int, float]]]:
    """Process data with given configuration."""
    pass

# Use dataclasses for structured data
@dataclass
class ProcessingConfig:
    batch_size: int = 1000
    timeout: float = 30.0
    retry_count: int = 3
```

## Error Handling
```python
# Specific exceptions for different error types
class DataValidationError(ValueError):
    """Raised when data fails validation."""
    pass

class ProcessingError(RuntimeError):
    """Raised when data processing fails."""
    pass

# Proper exception handling
try:
    result = risky_operation()
except SpecificError as e:
    logger.error(f"Operation failed: {e}")
    raise ProcessingError(f"Failed to process: {e}") from e
```

## Docstring Standards (NumPy Style)
```python
def calculate_metrics(
    data: pd.DataFrame,
    target_column: str,
    metric_types: List[str]
) -> Dict[str, float]:
    """
    Calculate various metrics for given dataset.

    Parameters
    ----------
    data : pd.DataFrame
        Input dataset with features and target
    target_column : str
        Name of the target column
    metric_types : List[str]
        List of metrics to calculate ['mse', 'mae', 'r2']

    Returns
    -------
    Dict[str, float]
        Dictionary mapping metric names to values

    Raises
    ------
    DataValidationError
        If target_column not found in data
    ValueError
        If metric_types contains unknown metric

    Examples
    --------
    >>> data = pd.DataFrame({'feature': [1, 2, 3], 'target': [1, 4, 9]})
    >>> metrics = calculate_metrics(data, 'target', ['mse', 'mae'])
    >>> metrics['mse']
    0.0
    """
```

## File Organization
```python
# Standard module structure
"""
Module docstring explaining purpose.
"""

# Standard library imports
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

# Third-party imports
import pandas as pd
import numpy as np
import requests

# Local imports
from .config import Settings
from .utils import helper_function
from ..core.processor import DataProcessor

# Module constants
DEFAULT_TIMEOUT = 30
MAX_RETRIES = 3

# Module-level variables (avoid globals)
logger = logging.getLogger(__name__)
```

## Configuration Management
```python
# Use pydantic for settings
from pydantic import BaseSettings, validator

class Settings(BaseSettings):
    """Application settings with validation."""
    
    database_url: str
    api_key: str
    debug: bool = False
    max_workers: int = 4
    
    @validator('max_workers')
    def validate_workers(cls, v):
        if v < 1 or v > 20:
            raise ValueError('max_workers must be between 1 and 20')
        return v
    
    class Config:
        env_file = '.env'
        env_file_encoding = 'utf-8'
```

## Testing Standards
```python
import pytest
from unittest.mock import Mock, patch
from pathlib import Path

class TestDataProcessor:
    """Test suite for DataProcessor class."""
    
    @pytest.fixture
    def sample_data(self):
        """Provide sample data for tests."""
        return pd.DataFrame({
            'id': [1, 2, 3],
            'value': [10, 20, 30]
        })
    
    def test_process_happy_path(self, sample_data):
        """Test normal processing workflow."""
        processor = DataProcessor()
        result = processor.process(sample_data)
        assert len(result) == 3
        assert 'processed_value' in result.columns
    
    def test_process_empty_data(self):
        """Test processing with empty dataset."""
        processor = DataProcessor()
        empty_df = pd.DataFrame()
        
        with pytest.raises(DataValidationError):
            processor.process(empty_df)
    
    @patch('requests.get')
    def test_api_call_with_mock(self, mock_get):
        """Test API integration with mocking."""
        mock_get.return_value.json.return_value = {'status': 'ok'}
        
        processor = DataProcessor()
        result = processor.fetch_data('test-url')
        assert result['status'] == 'ok'
```

## Logging
```python
import logging
from pathlib import Path

# Configure logging at module level
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def process_file(file_path: Path) -> None:
    """Process file with proper logging."""
    logger.info(f"Starting processing: {file_path}")
    
    try:
        # Processing logic
        result = expensive_operation(file_path)
        logger.info(f"Processing completed: {len(result)} records")
        
    except Exception as e:
        logger.error(f"Processing failed for {file_path}: {e}")
        raise
    
    finally:
        logger.debug("Cleanup completed")
```

## Performance Best Practices
```python
# Use generators for large datasets
def process_large_file(file_path: Path) -> Iterator[Dict[str, Any]]:
    """Process large file in chunks."""
    chunk_size = 1000
    
    for chunk in pd.read_csv(file_path, chunksize=chunk_size):
        for _, row in chunk.iterrows():
            yield process_row(row.to_dict())

# Cache expensive operations
from functools import lru_cache

@lru_cache(maxsize=128)
def expensive_calculation(input_value: str) -> float:
    """Cached expensive calculation."""
    # Expensive operation here
    return result

# Use pathlib for file operations
from pathlib import Path

def safe_file_operation(file_path: str) -> Optional[str]:
    """Safe file reading with pathlib."""
    path = Path(file_path)
    
    if not path.exists():
        logger.warning(f"File not found: {path}")
        return None
    
    if not path.is_file():
        logger.error(f"Path is not a file: {path}")
        return None
    
    return path.read_text(encoding='utf-8')
```
