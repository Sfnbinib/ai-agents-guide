#!/usr/bin/env python3
"""
Скрипт для создания файла в кодировке CP1251
"""
import os

def main():
    # Создаем директории если нужно
    os.makedirs("data/dirty", exist_ok=True)
    
    # Данные с русскими символами
    content = """order_id;order_date;status;amount;country
2007;2025-09-03;paid;555,00;RU
2008;2025-09-04;отменен;120,50;RU
2009;2025-09-05;оплачен;999,99;UA"""
    
    # Сохраняем в CP1251
    with open("data/dirty/sales_cp1251.csv", "w", encoding="cp1251") as f:
        f.write(content)
    
    print("✅ Создан файл: data/dirty/sales_cp1251.csv (cp1251)")
    print("📝 Содержит русские символы для тестирования кодировок")

if __name__ == "__main__":
    main()
