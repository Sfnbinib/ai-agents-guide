#!/usr/bin/env python3
"""
Data loading module - загружает UCI Wine dataset
"""
import pandas as pd
import numpy as np
from pathlib import Path
import requests
import argparse


def download_wine_data(data_dir: Path):
    """Скачать UCI Wine Quality dataset"""
    data_dir.mkdir(exist_ok=True)
    
    # URL датасета UCI Wine Quality (Red Wine)
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/wine-quality/winequality-red.csv"
    
    try:
        print(f"Downloading wine dataset from {url}...")
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        # Сохранить CSV
        wine_path = data_dir / "wine_data.csv"
        with open(wine_path, 'w', encoding='utf-8') as f:
            f.write(response.text)
        
        print(f"✅ Dataset saved to {wine_path}")
        
        # Проверить и показать статистику
        df = pd.read_csv(wine_path, sep=';')  # UCI Wine использует ';' как разделитель
        
        # Пересохранить с запятой как разделителем для удобства
        df.to_csv(wine_path, index=False)
        
        print(f"Dataset shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")
        print(f"Quality range: {df['quality'].min()} - {df['quality'].max()}")
        
        return wine_path
        
    except Exception as e:
        print(f"❌ Error downloading dataset: {e}")
        
        # Создать синтетические данные как fallback
        print("Creating synthetic wine data as fallback...")
        return create_synthetic_wine_data(data_dir)


def create_synthetic_wine_data(data_dir: Path):
    """Создать синтетические данные в стиле UCI Wine"""
    np.random.seed(42)
    n_samples = 1000
    
    # Генерируем признаки с реалистичными корреляциями
    data = {
        'fixed_acidity': np.random.normal(8.3, 1.7, n_samples),
        'volatile_acidity': np.random.normal(0.53, 0.18, n_samples),
        'citric_acid': np.random.normal(0.27, 0.19, n_samples),
        'residual_sugar': np.random.lognormal(0.7, 0.8, n_samples),
        'chlorides': np.random.normal(0.087, 0.047, n_samples),
        'free_sulfur_dioxide': np.random.normal(15.9, 10.5, n_samples),
        'total_sulfur_dioxide': np.random.normal(46.5, 32.9, n_samples),
        'density': np.random.normal(0.9967, 0.0019, n_samples),
        'pH': np.random.normal(3.31, 0.15, n_samples),
        'sulphates': np.random.normal(0.66, 0.17, n_samples),
        'alcohol': np.random.normal(10.4, 1.2, n_samples)
    }
    
    # Создать качество с корреляциями к alcohol и acidity
    quality_score = (
        0.3 * (data['alcohol'] - np.mean(data['alcohol'])) / np.std(data['alcohol']) +
        -0.2 * (data['volatile_acidity'] - np.mean(data['volatile_acidity'])) / np.std(data['volatile_acidity']) +
        0.1 * np.random.randn(n_samples)
    )
    
    # Преобразовать в дискретные оценки 3-8
    data['quality'] = np.clip(np.round(5.5 + quality_score), 3, 8).astype(int)
    
    df = pd.DataFrame(data)
    
    # Убедиться что значения положительные где нужно
    for col in ['fixed_acidity', 'citric_acid', 'residual_sugar', 'chlorides', 
                'free_sulfur_dioxide', 'total_sulfur_dioxide', 'sulphates', 'alcohol']:
        df[col] = np.abs(df[col])
    
    wine_path = data_dir / "wine_data.csv"
    df.to_csv(wine_path, index=False)
    
    print(f"✅ Synthetic dataset created: {wine_path}")
    print(f"Shape: {df.shape}")
    print(f"Quality distribution:\n{df['quality'].value_counts().sort_index()}")
    
    return wine_path


def load_wine_data(data_dir: Path = None):
    """Загрузить wine dataset"""
    if data_dir is None:
        data_dir = Path(__file__).parent.parent / "data"
    
    wine_path = data_dir / "wine_data.csv"
    
    if not wine_path.exists():
        print(f"Dataset not found at {wine_path}")
        print("Run with --download to fetch the data first")
        return None
    
    df = pd.read_csv(wine_path)
    print(f"✅ Loaded dataset: {df.shape}")
    return df


def main():
    parser = argparse.ArgumentParser(description="Wine dataset loader")
    parser.add_argument("--download", action="store_true", help="Download UCI Wine dataset")
    args = parser.parse_args()
    
    data_dir = Path(__file__).parent.parent / "data"
    
    if args.download:
        download_wine_data(data_dir)
    else:
        df = load_wine_data(data_dir)
        if df is not None:
            print("\nDataset preview:")
            print(df.head())
            print(f"\nDescriptive statistics:")
            print(df.describe())


if __name__ == "__main__":
    main()
