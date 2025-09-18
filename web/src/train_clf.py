#!/usr/bin/env python3
"""
Classification training module - классификация высококачественного вина
"""
import json
import time
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
from sklearn.preprocessing import StandardScaler
import joblib

from data import load_wine_data


def train_classification_model(data_dir: Path = None, models_dir: Path = None, quality_threshold: int = 7):
    """Обучить классификационную модель для определения высококачественного вина"""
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
    
    # Создать бинарную классификацию: качество >= threshold = высокое качество
    X = df.drop('quality', axis=1)
    y = (df['quality'] >= quality_threshold).astype(int)
    
    print(f"Training classification model on {len(df)} samples...")
    print(f"Binary classification: quality >= {quality_threshold}")
    print(f"Class distribution: {y.value_counts().to_dict()}")
    
    # Разделить данные
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Нормализация признаков
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Обучить модель
    start_time = time.time()
    
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42,
        n_jobs=-1,
        class_weight='balanced'  # для балансировки классов
    )
    
    model.fit(X_train_scaled, y_train)
    train_time = time.time() - start_time
    
    # Предсказания
    y_train_pred = model.predict(X_train_scaled)
    y_test_pred = model.predict(X_test_scaled)
    y_test_proba = model.predict_proba(X_test_scaled)[:, 1]  # вероятности положительного класса
    
    # Метрики
    train_accuracy = accuracy_score(y_train, y_train_pred)
    test_accuracy = accuracy_score(y_test, y_test_pred)
    
    precision = precision_score(y_test, y_test_pred, zero_division=0)
    recall = recall_score(y_test, y_test_pred, zero_division=0)
    f1 = f1_score(y_test, y_test_pred, zero_division=0)
    
    cm = confusion_matrix(y_test, y_test_pred)
    
    print(f"✅ Training completed in {train_time:.2f}s")
    print(f"Train Accuracy: {train_accuracy:.4f}")
    print(f"Test Accuracy: {test_accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall: {recall:.4f}")
    print(f"F1-Score: {f1:.4f}")
    print(f"Confusion Matrix:\n{cm}")
    
    # Важность признаков
    feature_importance = dict(zip(X.columns, model.feature_importances_))
    top_features = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)[:5]
    print(f"Top 5 important features: {top_features}")
    
    # Сохранить метрики
    metrics = {
        'model_type': 'RandomForestClassifier',
        'quality_threshold': quality_threshold,
        'train_accuracy': float(train_accuracy),
        'test_accuracy': float(test_accuracy),
        'accuracy': float(test_accuracy),  # основная метрика
        'precision': float(precision),
        'recall': float(recall),
        'f1_score': float(f1),
        'train_time_sec': float(train_time),
        'n_samples': len(df),
        'n_features': len(X.columns),
        'class_distribution': y.value_counts().to_dict(),
        'feature_importance': feature_importance,
        'confusion_matrix': cm.tolist(),
        'y_true': y_test.tolist(),  # для анализа
        'y_pred': y_test_pred.tolist(),
        'y_proba': y_test_proba.tolist()
    }
    
    metrics_path = models_dir / "metrics_clf.json"
    with open(metrics_path, 'w') as f:
        json.dump(metrics, f, indent=2)
    
    print(f"📊 Metrics saved to {metrics_path}")
    
    # Сохранить модель и скейлер
    model_path = models_dir / "classification_model.pkl"
    scaler_path = models_dir / "classification_scaler.pkl"
    
    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)
    
    print(f"🤖 Model saved to {model_path}")
    
    # Записать в traces для трекинга экспериментов
    log_experiment_trace(
        model_type='classification',
        accuracy=test_accuracy,
        f1_score=f1,
        precision=precision,
        recall=recall,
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
    print("🚀 Starting classification model training...")
    metrics = train_classification_model(quality_threshold=7)
    
    if metrics:
        print(f"\n🎯 Final Results:")
        print(f"  Accuracy: {metrics['accuracy']:.4f}")
        print(f"  F1-Score: {metrics['f1_score']:.4f}")
        print(f"  Precision: {metrics['precision']:.4f}")
        print(f"  Recall: {metrics['recall']:.4f}")
        print(f"  Training Time: {metrics['train_time_sec']:.2f}s")
        print(f"\n✅ Training complete! Check web/models/ for saved artifacts.")


if __name__ == "__main__":
    main()
