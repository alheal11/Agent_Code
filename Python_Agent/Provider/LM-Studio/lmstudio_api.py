import requests
import json
from typing import Dict, Any, Optional

class LMStudioAPI:
    def __init__(self, base_url: str = "http://localhost:1234"):
        self.base_url = base_url
        self.api_url = f"{base_url}/v1"
    
    def generate(self, model: str, prompt: str, **kwargs) -> Dict[str, Any]:
        """Generate text using LM Studio API"""
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            **kwargs
        }
        
        response = requests.post(f"{self.api_url}/completions", json=payload)
        response.raise_for_status()
        return response.json()
    
    def chat(self, model: str, messages: list, **kwargs) -> Dict[str, Any]:
        """Chat with LM Studio model"""
        payload = {
            "model": model,
            "messages": messages,
            "stream": False,
            **kwargs
        }
        
        response = requests.post(f"{self.api_url}/chat/completions", json=payload)
        response.raise_for_status()
        return response.json()
    
    def list_models(self) -> Dict[str, Any]:
        """List available models"""
        response = requests.get(f"{self.api_url}/models")
        response.raise_for_status()
        return response.json()