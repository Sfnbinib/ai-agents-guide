#!/usr/bin/env python3
"""
Regression training module - предсказание качества вина
"""
import json
import time
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler
import joblib

from data import load_wine_data


def train_regression_model(data_dir: Path = None, models_dir: Path = None):
    """Обучить регрессионную модель для предсказания качества"""
    if data_dir is None:
        data_dir = Path(__file__).parent.parent / "data"
    if models_dir is None:
        models_dir = Path(__file__).parent.parent / "models"
    
    models_dir.mkdir(exist_ok=True)
    
    # Загрузить данные
    print("Loading wine dataset...")
    df = load_wine_data(data_dir)
    if df is None:
        print("❌ Cannot load dataset. Run data.py --download first")
        return
    
    # Подготовить данные
    X = df.drop('quality', axis=1)
    y = df['quality']
    
    print(f"Training regression model on {len(df)} samples...")
    
    # Разделить данные
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Нормализация признаков
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Обучить модель
    start_time = time.time()
    
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_train_scaled, y_train)
    train_time = time.time() - start_time
    
    # Предсказания
    y_train_pred = model.predict(X_train_scaled)
    y_test_pred = model.predict(X_test_scaled)
    
    # Метрики
    train_rmse = np.sqrt(mean_squared_error(y_train, y_train_pred))
    test_rmse = np.sqrt(mean_squared_error(y_test, y_test_pred))
    train_r2 = r2_score(y_train, y_train_pred)
    test_r2 = r2_score(y_test, y_test_pred)
    
    print(f"✅ Training completed in {train_time:.2f}s")
    print(f"Train RMSE: {train_rmse:.4f}, R²: {train_r2:.4f}")
    print(f"Test RMSE: {test_rmse:.4f}, R²: {test_r2:.4f}")
    
    # Важность признаков
    feature_importance = dict(zip(X.columns, model.feature_importances_))
    top_features = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)[:5]
    print(f"Top 5 important features: {top_features}")
    
    # Сохранить метрики
    metrics = {
        'model_type': 'RandomForestRegressor',
        'train_rmse': float(train_rmse),
        'test_rmse': float(test_rmse),
        'rmse': float(test_rmse),  # основная метрика
        'train_r2': float(train_r2),
        'test_r2': float(test_r2),
        'r2_score': float(test_r2),  # основная метрика
        'train_time_sec': float(train_time),
        'n_samples': len(df),
        'n_features': len(X.columns),
        'feature_importance': feature_importance,
        'y_true': y_test.tolist(),  # для графиков
        'y_pred': y_test_pred.tolist()
    }
    
    metrics_path = models_dir / "metrics_reg.json"
    with open(metrics_path, 'w') as f:
        json.dump(metrics, f, indent=2)
    
    print(f"📊 Metrics saved to {metrics_path}")
    
    # Сохранить модель и скейлер
    model_path = models_dir / "regression_model.pkl"
    scaler_path = models_dir / "regression_scaler.pkl"
    
    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)
    
    print(f"🤖 Model saved to {model_path}")
    
    # Записать в traces для трекинга экспериментов
    log_experiment_trace(
        model_type='regression',
        rmse=test_rmse,
        r2_score=test_r2,
        train_time=train_time,
        n_samples=len(df)
    )
    
    return metrics


def log_experiment_trace(model_type: str, **metrics):
    """Записать эксперимент в traces.jsonl"""
    reports_dir = Path(__file__).parent.parent / "reports"
    reports_dir.mkdir(exist_ok=True)
    
    trace_entry = {
        'model_type': model_type,
        'run_id': f"{model_type}_{int(time.time())}",
        'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
        **metrics
    }
    
    traces_path = reports_dir / "traces.jsonl"
    with open(traces_path, 'a') as f:
        f.write(json.dumps(trace_entry) + '\n')
    
    print(f"📝 Experiment logged to {traces_path}")


def main():
    """Основная функция обучения"""
    print("🚀 Starting regression model training...")
    metrics = train_regression_model()
    
    if metrics:
        print(f"\n🎯 Final Results:")
        print(f"  RMSE: {metrics['rmse']:.4f}")
        print(f"  R² Score: {metrics['r2_score']:.4f}")
        print(f"  Training Time: {metrics['train_time_sec']:.2f}s")
        print(f"\n✅ Training complete! Check web/models/ for saved artifacts.")


if __name__ == "__main__":
    main()
