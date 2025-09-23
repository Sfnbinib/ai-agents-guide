"""
Factory function for creating LLM clients.
"""
import os
from typing import Optional, Dict, Any

from .base import LLMClient
from .ollama_client import OllamaClient


def get_llm_client(cfg: Optional[Dict[str, Any]] = None) -> LLMClient:
    """
    Factory function to get the appropriate LLM client based on configuration.
    
    Args:
        cfg: Optional configuration dictionary
        
    Returns:
        LLM client instance
    """
    provider = os.getenv("LLM_PROVIDER", "ollama").lower()
    
    if provider == "openai":
        try:
            from .openai_client import OpenAIClient
            return OpenAIClient()
        except ImportError:
            print("Warning: OpenAI dependencies not available, falling back to Ollama")
            return OllamaClient()
        except Exception as e:
            print(f"Warning: Failed to initialize OpenAI client ({e}), falling back to Ollama")
            return OllamaClient()
    
    # Default to Ollama for any other provider or when OpenAI is not available
    return OllamaClient()