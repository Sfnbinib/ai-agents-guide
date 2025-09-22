import os
import json
from typing import List, Dict, Any
from .base import LLMClient

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    OpenAI = None


MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
TEMP = float(os.getenv("AGENT_TEMPERATURE", "0.2"))


class OpenAIClient(LLMClient):
    """OpenAI API клиент"""
    
    def __init__(self):
        if not OPENAI_AVAILABLE:
            raise ImportError("OpenAI library not installed. Run: pip install openai")
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY environment variable not set")
        
        self.client = OpenAI(api_key=api_key)
    
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Генерация текста через OpenAI API"""
        # Фильтруем kwargs для OpenAI API
        openai_kwargs = {k: v for k, v in kwargs.items() if v is not None}
        
        response = self.client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=TEMP,
            **openai_kwargs
        )
        
        return response.choices[0].message.content
    
    def generate_json(self, messages: List[Dict[str, str]], schema: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Генерация JSON ответа через OpenAI API"""
        response = self.client.chat.completions.create(
            model=MODEL,
            temperature=TEMP,
            messages=messages,
            response_format={"type": "json_object"}
        )
        
        try:
            return json.loads(response.choices[0].message.content)
        except json.JSONDecodeError as e:
            return {"error": "json_decode_failed", "raw": response.choices[0].message.content[:500]}
