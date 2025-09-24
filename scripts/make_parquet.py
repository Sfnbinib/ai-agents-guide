#!/usr/bin/env python3
"""
Скрипт для создания Parquet файла из чистого CSV
"""
import pandas as pd
import os

def main():
    # Создаем директории если нужно
    os.makedirs("data/clean", exist_ok=True)
    
    # Читаем чистый CSV
    df = pd.read_csv("data/clean/sales_clean.csv")
    
    # Сохраняем в Parquet
    df.to_parquet("data/clean/sales_clean.parquet", index=False)
    
    print("✅ Создан файл: data/clean/sales_clean.parquet")
    print(f"📊 Строк: {len(df)}, Столбцов: {len(df.columns)}")

if __name__ == "__main__":
    main()
