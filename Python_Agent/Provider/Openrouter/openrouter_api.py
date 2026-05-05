import requests
import json
from typing import Dict, Any, Optional

class OpenRouterAPI:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://openrouter.ai/api/v1"
        self.api_url = f"{self.base_url}"
    
    def generate(self, model: str, prompt: str, **kwargs) -> Dict[str, Any]:
        """Generate text using OpenRouter API"""
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            **kwargs
        }
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        response = requests.post(f"{self.api_url}/completions", json=payload, headers=headers)
        response.raise_for_status()
        return response.json()
    
    def chat(self, model: str, messages: list, **kwargs) -> Dict[str, Any]:
        """Chat with OpenRouter model"""
        payload = {
            "model": model,
            "messages": messages,
            "stream": False,
            **kwargs
        }
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        response = requests.post(f"{self.api_url}/chat/completions", json=payload, headers=headers)
        response.raise_for_status()
        return response.json()
    
    def list_models(self) -> Dict[str, Any]:
        """List available models"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        response = requests.get(f"{self.api_url}/models", headers=headers)
        response.raise_for_status()
        return response.json()