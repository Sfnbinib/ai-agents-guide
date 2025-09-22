import os
import requests
import json
import re
from typing import List, Dict, Any
from .base import LLMClient


BASE = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")
TEMP = float(os.getenv("AGENT_TEMPERATURE", "0.2"))


class OllamaClient(LLMClient):
    """Ollama LLM клиент для локальных моделей"""
    
    def _call(self, prompt: str) -> str:
        """Базовый вызов Ollama API"""
        payload = {
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": TEMP}
        }
        
        r = requests.post(f"{BASE}/api/generate", json=payload, timeout=120)
        r.raise_for_status()
        return r.json().get("response", "").strip()
    
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Генерация текста из сообщений"""
        text = "\n".join([f"{m['role'].upper()}: {m['content']}" for m in messages])
        return self._call(text)
    
    def generate_json(self, messages: List[Dict[str, str]], schema: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Генерация JSON ответа с валидацией"""
        guard = "Отвечай СТРОГИМ JSON без текста вокруг."
        prompt = guard + "\n\n" + "\n".join([f"{m['role'].upper()}: {m['content']}" for m in messages])
        
        out = self._call(prompt)
        
        try:
            return json.loads(out)
        except json.JSONDecodeError:
            # Попытка извлечь JSON из ответа
            match = re.search(r"\{[\s\S]*\}", out)
            if match:
                try:
                    return json.loads(match.group(0))
                except json.JSONDecodeError:
                    pass
            
            return {"error": "bad_json", "raw": out[:500]}
