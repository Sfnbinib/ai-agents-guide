"""
Abstract base class for LLM clients.
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional


class LLMClient(ABC):
    """Abstract base class for all LLM providers."""
    
    @abstractmethod
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """
        Generate text response from messages.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content' keys
            **kwargs: Additional parameters for the LLM
            
        Returns:
            Generated text response
        """
        pass
    
    @abstractmethod
    def generate_json(self, messages: List[Dict[str, str]], schema: Optional[Dict[str, Any]] = None, **kwargs) -> Dict[str, Any]:
        """
        Generate JSON-structured response from messages.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content' keys
            schema: Optional JSON schema for response validation
            **kwargs: Additional parameters for the LLM
            
        Returns:
            Parsed JSON response as dictionary
        """
        pass