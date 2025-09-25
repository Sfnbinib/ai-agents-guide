"""
UI Helper utilities for AI Agents Guide project.

Provides convenient functions for:
- Setting up project directories
- Creating sample datasets
- Managing LLM provider configuration
- Writing files with automatic directory creation
"""

import os
import json
import pathlib
import duckdb
from typing import Optional, Dict, Any

ROOT = pathlib.Path(__file__).resolve().parent.parent


def ensure_dirs() -> None:
    """Create all necessary project directories."""
    directories = [
        "data/clean",
        "data/dirty", 
        "data/json",
        "reports",
        "artifacts",
        "logs"
    ]
    
    for directory in directories:
        (ROOT / directory).mkdir(parents=True, exist_ok=True)
    
    print("✅ Created project directories")


def write(path: str, content: str, encoding: str = "utf-8") -> str:
    """
    Write content to file with automatic directory creation.
    
    Parameters
    ----------
    path : str
        Relative path from project root
    content : str
        Content to write
    encoding : str, default 'utf-8'
        File encoding
        
    Returns
    -------
    str
        Absolute path to written file
    """
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding=encoding)
    return str(p)


def make_sample_datasets() -> bool:
    """
    Create comprehensive sample datasets for testing and demonstration.
    
    Creates:
    - Clean CSV data (sales_clean.csv)
    - Dirty CSV with format issues (sales_dirty.csv)
    - Clean JSONL events (events_clean.jsonl)
    - Dirty JSONL with schema issues (events_dirty.jsonl)
    - Parquet version of clean data
    
    Returns
    -------
    bool
        True if successful
    """
    ensure_dirs()
    
    # Clean sales data - reference format
    write("data/clean/sales_clean.csv",
"""order_id,order_date,status,amount,country
1001,2025-09-01,paid,1299.50,NL
1002,2025-09-01,paid,250.00,DE
1003,2025-09-02,refunded,99.99,NL
1004,2025-09-02,paid,780.00,FR
1005,2025-09-03,paid,120.00,NL
1006,2025-09-03,pipeline,0.00,BE""")

    # Dirty sales data - multiple format issues
    write("data/dirty/sales_dirty.csv",
"""order_id;order_date;status;amount;country;currency
2001;2025/9/01;paid;1299,50;NL;EUR
2002;2025-09-01;;250;DE;EUR
2003;09-02-2025;refunded;abc;NL;EUR
2004;2025.09.02;PAID;780.00;FR;EUR
2005;??;paid;120;NL;EUR
2006;2025-09-03;PIPELINE;;BE;EUR""")

    # Clean JSONL events
    write("data/json/events_clean.jsonl",
'{"ts":"2025-09-01T10:15:00Z","user_id":"u123","event":"signup","country":"NL"}\n'
'{"ts":"2025-09-01T11:05:14Z","user_id":"u124","event":"purchase","amount":1299.5,"currency":"EUR"}\n'
'{"ts":"2025-09-02T08:00:00Z","user_id":"u125","event":"refund","amount":99.99,"currency":"EUR"}')

    # Dirty JSONL events - schema inconsistencies
    write("data/json/events_dirty.jsonl",
'{"ts":"2025/09/01 10:15","user":"u200","event":"signup"}\n'
'{"ts":null,"user_id":"u201","event":"purchase","amount":"250","currency":"EUR"}\n'
'{"timestamp":"2025-09-02T08:00:00Z","id":"u202","evt":"refund","amount":"abc"}')

    # Create parquet from clean CSV using DuckDB
    try:
        duckdb.sql(f"""
        COPY (SELECT * FROM '{ROOT}/data/clean/sales_clean.csv')
        TO '{ROOT}/data/clean/sales_clean.parquet' (FORMAT 'parquet');
        """)
        print("✅ Created Parquet file from clean CSV")
    except Exception as e:
        print(f"⚠️  Warning: Could not create Parquet file: {e}")
        print("   Make sure DuckDB is installed: pip install duckdb")
    
    print("✅ Created sample datasets:")
    print("   - data/clean/sales_clean.csv")
    print("   - data/dirty/sales_dirty.csv")
    print("   - data/json/events_clean.jsonl")
    print("   - data/json/events_dirty.jsonl")
    print("   - data/clean/sales_clean.parquet")
    
    return True


def set_llm_provider(provider: str) -> bool:
    """
    Configure LLM provider in .env file.
    
    Parameters
    ----------
    provider : str
        LLM provider name ('ollama' or 'openai')
        
    Returns
    -------
    bool
        True if successful
    """
    env_path = ROOT / ".env"
    
    # Read existing .env or create empty dict
    lines = env_path.read_text(encoding="utf-8").splitlines() if env_path.exists() else []
    kv = {}
    
    # Parse existing key-value pairs
    for line in lines:
        if "=" in line and not line.strip().startswith("#"):
            key, value = line.split("=", 1)
            kv[key.strip()] = value.strip()
    
    # Set provider-specific configuration
    kv["LLM_PROVIDER"] = provider
    
    if provider == "ollama":
        kv.setdefault("OLLAMA_BASE_URL", "http://localhost:11434")
        kv.setdefault("OLLAMA_MODEL", "llama3.1")
        kv.setdefault("AGENT_TEMPERATURE", "0.2")
        print(f"✅ Configured for Ollama:")
        print(f"   - Base URL: {kv['OLLAMA_BASE_URL']}")
        print(f"   - Model: {kv['OLLAMA_MODEL']}")
        
    elif provider == "openai":
        kv.setdefault("OPENAI_MODEL", "gpt-4o-mini")
        kv.setdefault("AGENT_TEMPERATURE", "0.2")
        if "OPENAI_API_KEY" not in kv:
            kv["OPENAI_API_KEY"] = "your_openai_key_here"
            print("⚠️  Remember to set your OPENAI_API_KEY in .env")
        print(f"✅ Configured for OpenAI:")
        print(f"   - Model: {kv['OPENAI_MODEL']}")
        
    else:
        print(f"❌ Unknown provider: {provider}")
        print("   Supported providers: 'ollama', 'openai'")
        return False
    
    # Write updated .env file
    env_content = "\n".join(f"{k}={v}" for k, v in kv.items())
    env_path.write_text(env_content, encoding="utf-8")
    
    print(f"✅ Updated .env with {provider} configuration")
    return True


def get_project_status() -> Dict[str, Any]:
    """
    Get current project status and configuration.
    
    Returns
    -------
    Dict[str, Any]
        Project status information
    """
    status = {
        "project_root": str(ROOT),
        "directories": {},
        "datasets": {},
        "llm_config": {},
        "git_status": None
    }
    
    # Check directories
    directories = ["data/clean", "data/dirty", "data/json", "reports", "src", "tests"]
    for directory in directories:
        dir_path = ROOT / directory
        status["directories"][directory] = {
            "exists": dir_path.exists(),
            "files": len(list(dir_path.glob("*"))) if dir_path.exists() else 0
        }
    
    # Check datasets
    datasets = [
        "data/clean/sales_clean.csv",
        "data/dirty/sales_dirty.csv", 
        "data/json/events_clean.jsonl",
        "data/json/events_dirty.jsonl",
        "data/clean/sales_clean.parquet"
    ]
    for dataset in datasets:
        dataset_path = ROOT / dataset
        status["datasets"][dataset] = dataset_path.exists()
    
    # Check LLM configuration
    env_path = ROOT / ".env"
    if env_path.exists():
        try:
            lines = env_path.read_text().splitlines()
            for line in lines:
                if "=" in line and not line.strip().startswith("#"):
                    key, value = line.split("=", 1)
                    if key.strip() in ["LLM_PROVIDER", "OLLAMA_MODEL", "OPENAI_MODEL"]:
                        status["llm_config"][key.strip()] = value.strip()
        except Exception:
            status["llm_config"]["error"] = "Could not read .env file"
    
    return status


def print_project_status() -> None:
    """Print formatted project status report."""
    status = get_project_status()
    
    print("📊 AI Agents Guide - Project Status")
    print("=" * 40)
    
    print("\n📁 Directories:")
    for directory, info in status["directories"].items():
        icon = "✅" if info["exists"] else "❌"
        print(f"   {icon} {directory} ({info['files']} files)")
    
    print("\n📊 Sample Datasets:")
    for dataset, exists in status["datasets"].items():
        icon = "✅" if exists else "❌"
        print(f"   {icon} {dataset}")
    
    print("\n🤖 LLM Configuration:")
    if status["llm_config"]:
        for key, value in status["llm_config"].items():
            print(f"   • {key}: {value}")
    else:
        print("   ❌ No .env configuration found")
    
    print(f"\n📍 Project Root: {status['project_root']}")


# Convenience functions for quick setup
def quick_setup() -> None:
    """Perform complete project setup."""
    print("🚀 Quick Setup - AI Agents Guide")
    ensure_dirs()
    make_sample_datasets()
    set_llm_provider("ollama")  # Default to Ollama
    print("\n✅ Setup complete! Run print_project_status() to verify.")


if __name__ == "__main__":
    # Demo usage
    print("🎯 AI Agents Guide - UI Helpers Demo")
    print_project_status()
    
    print("\n" + "="*50)
    print("Available functions:")
    print("- ensure_dirs() - Create project directories")
    print("- make_sample_datasets() - Generate test data")
    print("- set_llm_provider('ollama'|'openai') - Configure LLM")
    print("- print_project_status() - Show project status")
    print("- quick_setup() - Complete setup in one command")
