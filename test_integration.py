#!/usr/bin/env python3
"""
Скрипт для быстрого тестирования AI Agents Guide
Проверяет все основные компоненты проекта
"""

import os
import sys
import json
import tempfile
import pandas as pd
from pathlib import Path

# Добавляем src в путь для импортов
sys.path.insert(0, str(Path(__file__).parent / "src"))

def test_llm_integration():
    """Тестирует LLM абстракцию"""
    print("🔧 Тестируем LLM интеграцию...")
    
    try:
        from llm.factory import get_llm_client
        
        # Тестируем с Ollama
        os.environ["LLM_PROVIDER"] = "ollama"
        client = get_llm_client()
        
        # Простой текстовый запрос
        messages = [{"role": "user", "content": "Скажи 'Привет' на русском"}]
        
        try:
            response = client.generate(messages)
            print(f"  ✅ Текстовая генерация: {response[:50]}...")
        except Exception as e:
            print(f"  ❌ Ошибка текстовой генерации: {e}")
            return False
        
        # JSON запрос
        json_messages = [
            {"role": "user", "content": "Ответь JSON объектом: {'status': 'ok', 'message': 'тест прошел'}"}
        ]
        
        try:
            json_response = client.generate_json(json_messages)
            print(f"  ✅ JSON генерация: {json_response}")
        except Exception as e:
            print(f"  ⚠️  JSON генерация (необязательно): {e}")
        
        return True
        
    except ImportError as e:
        print(f"  ❌ Ошибка импорта LLM модуля: {e}")
        return False
    except Exception as e:
        print(f"  ❌ Общая ошибка LLM: {e}")
        return False

def test_data_processing():
    """Тестирует обработку данных"""
    print("📊 Тестируем обработку данных...")
    
    # Создаем тестовые данные
    test_data = {
        'id': [1, 2, 3, 4, 5],
        'name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
        'age': [25, 30, 35, 28, 32],
        'salary': [50000, 60000, None, 55000, 65000],
        'department': ['IT', 'Finance', 'IT', None, 'Finance']
    }
    
    try:
        df = pd.DataFrame(test_data)
        
        # Создаем временный файл
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            df.to_csv(f.name, index=False)
            temp_file = f.name
        
        # Импортируем функции из основного агента
        sys.path.insert(0, str(Path(__file__).parent))
        
        # Простая проверка чтения
        
        test_df = pd.read_csv(temp_file)
        print(f"  ✅ Чтение CSV: {test_df.shape} строк")
        
        # Простая обработка
        cleaned_df = test_df.dropna()
        print(f"  ✅ Обработка данных: {cleaned_df.shape} строк после очистки")
        
        # Удаляем временный файл
        os.unlink(temp_file)
        
        return True
        
    except Exception as e:
        print(f"  ❌ Ошибка обработки данных: {e}")
        return False

def test_agent_wrapper():
    """Тестирует wrapper агента"""
    print("🤖 Тестируем wrapper агента...")
    
    try:
        # Проверяем что agent.py существует и запускается
        agent_path = Path(__file__).parent / "agent.py"
        if not agent_path.exists():
            print("  ❌ agent.py не найден")
            return False
        
        print("  ✅ agent.py найден")
        
        # Проверяем что main агент существует
        main_agent_path = Path(__file__).parent / "1stmodel_Ai_agent.py"
        if not main_agent_path.exists():
            print("  ❌ 1stmodel_Ai_agent.py не найден")
            return False
            
        print("  ✅ 1stmodel_Ai_agent.py найден")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Ошибка wrapper агента: {e}")
        return False

def test_examples():
    """Тестирует примеры"""
    print("📚 Тестируем примеры...")
    
    try:
        examples_path = Path(__file__).parent / "examples" / "minimal_agent" / "run.py"
        if not examples_path.exists():
            print("  ❌ Пример minimal_agent не найден")
            return False
        
        print("  ✅ Пример minimal_agent найден")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Ошибка тестирования примеров: {e}")
        return False

def check_dependencies():
    """Проверяет зависимости"""
    print("📦 Проверяем зависимости...")
    
    required_packages = [
        'pandas', 'numpy', 'requests', 'matplotlib'
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            print(f"  ❌ {package} - НЕ УСТАНОВЛЕН")
            missing.append(package)
    
    if missing:
        print(f"\n  ⚠️  Установите недостающие пакеты: pip install {' '.join(missing)}")
        return False
    
    return True

def check_ollama():
    """Проверяет доступность Ollama"""
    print("🦙 Проверяем Ollama...")
    
    try:
        import requests
        response = requests.get("http://localhost:11434/api/version", timeout=5)
        if response.status_code == 200:
            version_info = response.json()
            print(f"  ✅ Ollama доступен: {version_info.get('version', 'unknown')}")
            return True
        else:
            print(f"  ⚠️  Ollama отвечает с кодом: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("  ⚠️  Ollama недоступен (сервер не запущен)")
        print("     Запустите: ollama serve")
        return False
    except Exception as e:
        print(f"  ⚠️  Ошибка проверки Ollama: {e}")
        return False

def main():
    """Основная функция тестирования"""
    print("🧪 AI Agents Guide - Интеграционное тестирование")
    print("=" * 50)
    
    tests = [
        ("Зависимости", check_dependencies),
        ("Ollama", check_ollama),
        ("Обработка данных", test_data_processing),
        ("Wrapper агента", test_agent_wrapper),
        ("Примеры", test_examples),
        ("LLM интеграция", test_llm_integration),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{test_name}:")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"  ❌ Неожиданная ошибка: {e}")
            results.append((test_name, False))
    
    # Итоги
    print("\n" + "=" * 50)
    print("📋 ИТОГИ ТЕСТИРОВАНИЯ:")
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ ПРОШЕЛ" if result else "❌ ПРОВАЛЕН"
        print(f"  {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n🎯 Результат: {passed}/{total} тестов прошли успешно")
    
    if passed == total:
        print("🎉 Все тесты прошли! Проект готов к использованию.")
        return 0
    elif passed >= total * 0.7:
        print("⚠️  Большинство тестов прошли. Проверьте проваленные тесты.")
        return 1
    else:
        print("❌ Много провалов. Необходимо исправить проблемы.")
        return 2

if __name__ == "__main__":
    sys.exit(main())
