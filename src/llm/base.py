from abc import ABC, abstractmethod
from typing import List, Dict, Any


class LLMClient(ABC):
    """Базовый интерфейс для всех LLM провайдеров"""
    
    @abstractmethod
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Генерация текста по сообщениям"""
        pass
    
    @abstractmethod
    def generate_json(self, messages: List[Dict[str, str]], schema: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """Генерация структурированного JSON ответа"""
        pass
