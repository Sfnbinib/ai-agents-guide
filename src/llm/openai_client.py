"""
OpenAI client implementation for LLM interface.
"""
import os
import json
from typing import List, Dict, Any, Optional

from .base import LLMClient


class OpenAIClient(LLMClient):
    """OpenAI client implementation."""
    
    def __init__(self):
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        self.temperature = float(os.getenv("AGENT_TEMPERATURE", "0.2"))
        
        try:
            import openai
            self.client = openai.OpenAI(
                api_key=os.getenv("OPENAI_API_KEY")
            )
        except ImportError:
            raise ImportError("OpenAI package not installed. Install with: pip install openai")
        except Exception as e:
            raise Exception(f"Failed to initialize OpenAI client: {e}")
    
    def _filter_kwargs(self, kwargs: Dict[str, Any]) -> Dict[str, Any]:
        """Filter kwargs to only include valid OpenAI parameters."""
        valid_params = {
            'temperature', 'max_tokens', 'top_p', 'frequency_penalty',
            'presence_penalty', 'stop', 'logit_bias', 'user', 'seed'
        }
        return {k: v for k, v in kwargs.items() if k in valid_params}
    
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Generate text response using OpenAI API."""
        filtered_kwargs = self._filter_kwargs(kwargs)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                **filtered_kwargs
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            raise Exception(f"OpenAI API error: {e}")
    
    def generate_json(self, messages: List[Dict[str, str]], schema: Optional[Dict[str, Any]] = None, **kwargs) -> Dict[str, Any]:
        """Generate JSON response using OpenAI API with structured output."""
        filtered_kwargs = self._filter_kwargs(kwargs)
        
        # Add JSON instruction to the last user message if no schema provided
        if not schema and messages and messages[-1].get("role") == "user":
            messages[-1]["content"] += "\n\nPlease respond with valid JSON only."
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                response_format={"type": "json_object"},
                **filtered_kwargs
            )
            
            response_content = response.choices[0].message.content
            return json.loads(response_content)
            
        except json.JSONDecodeError as e:
            raise Exception(f"Failed to parse JSON response: {e}")
        except Exception as e:
            raise Exception(f"OpenAI API error: {e}")