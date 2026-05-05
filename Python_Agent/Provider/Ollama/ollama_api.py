import requests
import json
from typing import Dict, Any, Optional

class OllamaAPI:
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
    
    def generate(self, model: str, prompt: str, **kwargs) -> Dict[str, Any]:
        """Generate text using Ollama API"""
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            **kwargs
        }
        
        response = requests.post(f"{self.api_url}/generate", json=payload)
        response.raise_for_status()
        return response.json()
    
    def chat(self, model: str, messages: list, **kwargs) -> Dict[str, Any]:
        """Chat with Ollama model"""
        payload = {
            "model": model,
            "messages": messages,
            "stream": False,
            **kwargs
        }
        
        response = requests.post(f"{self.api_url}/chat", json=payload)
        response.raise_for_status()
        return response.json()
    
    def list_models(self) -> Dict[str, Any]:
        """List available models"""
        response = requests.get(f"{self.api_url}/tags")
        response.raise_for_status()
        return response.json()
    
    def pull_model(self, model: str) -> Dict[str, Any]:
        """Pull a model"""
        payload = {"name": model}
        response = requests.post(f"{self.api_url}/pull", json=payload)
        response.raise_for_status()
        return response.json()
    
    def delete_model(self, model: str) -> Dict[str, Any]:
        """Delete a model"""
        payload = {"name": model}
        response = requests.delete(f"{self.api_url}/delete", json=payload)
        response.raise_for_status()
        return response.json()