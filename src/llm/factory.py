import os
from .ollama_client import OllamaClient

try:
    from .openai_client import OpenAIClient
except ImportError:
    OpenAIClient = None


def get_llm_client(cfg: dict = None):
    """Фабрика LLM клиентов с автоматическим выбором провайдера"""
    provider = (cfg or {}).get("provider") or os.getenv("LLM_PROVIDER", "ollama")
    
    if provider == "openai" and OpenAIClient:
        return OpenAIClient()
    
    # Дефолт — локально и бесплатно через Ollama
    return OllamaClient()
