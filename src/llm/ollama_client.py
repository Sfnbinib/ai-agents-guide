"""
Ollama client implementation for LLM interface.
"""
import os
import json
import re
import requests
from typing import List, Dict, Any, Optional

from .base import LLMClient


class OllamaClient(LLMClient):
    """Ollama client implementation."""
    
    def __init__(self):
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.model = os.getenv("OLLAMA_MODEL", "llama3.1")
        self.temperature = float(os.getenv("AGENT_TEMPERATURE", "0.2"))
        self.timeout = 120
    
    def _messages_to_prompt(self, messages: List[Dict[str, str]]) -> str:
        """Convert messages list to a simple prompt format."""
        prompt_parts = []
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            if role == "system":
                prompt_parts.append(f"System: {content}")
            elif role == "user":
                prompt_parts.append(f"User: {content}")
            elif role == "assistant":
                prompt_parts.append(f"Assistant: {content}")
        return "\n\n".join(prompt_parts)
    
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Generate text response using Ollama API."""
        prompt = self._messages_to_prompt(messages)
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": self.temperature,
                **kwargs
            }
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=self.timeout
            )
            response.raise_for_status()
            
            result = response.json()
            return result.get("response", "")
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Ollama API error: {e}")
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse Ollama response: {e}")
    
    def generate_json(self, messages: List[Dict[str, str]], schema: Optional[Dict[str, Any]] = None, **kwargs) -> Dict[str, Any]:
        """Generate JSON response using Ollama API with JSON parsing."""
        # Add JSON instruction to the last user message
        if messages and messages[-1].get("role") == "user":
            messages[-1]["content"] += "\n\nPlease respond with valid JSON only."
        
        response_text = self.generate(messages, **kwargs)
        
        # Try to parse JSON directly
        try:
            return json.loads(response_text)
        except json.JSONDecodeError:
            # Fallback: extract JSON using regex
            json_patterns = [
                r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}',  # Simple nested JSON
                r'```json\s*(\{.*?\})\s*```',         # JSON in code blocks
                r'```\s*(\{.*?\})\s*```',             # JSON in generic code blocks
            ]
            
            for pattern in json_patterns:
                matches = re.findall(pattern, response_text, re.DOTALL)
                for match in matches:
                    try:
                        return json.loads(match)
                    except json.JSONDecodeError:
                        continue
            
            # If no valid JSON found, raise error
            raise Exception(f"Could not extract valid JSON from response: {response_text}")