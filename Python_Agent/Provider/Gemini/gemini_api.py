import requests
import json
from typing import Dict, Any, Optional

class GeminiAPI:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://generativelanguage.googleapis.com/v1beta"
        self.api_url = f"{self.base_url}/models"
    
    def generate(self, model: str, prompt: str, **kwargs) -> Dict[str, Any]:
        """Generate text using Gemini API"""
        url = f"{self.api_url}/{model}:generateContent?key={self.api_key}"
        payload = {
            "contents": [{
                "parts": [{
                    "text": prompt
                }]
            }],
            "generationConfig": kwargs
        }
        
        response = requests.post(url, json=payload)
        response.raise_for_status()
        return response.json()
    
    def chat(self, model: str, messages: list, **kwargs) -> Dict[str, Any]:
        """Chat with Gemini model"""
        url = f"{self.api_url}/{model}:generateContent?key={self.api_key}"
        
        # Convert messages to Gemini format
        contents = []
        for msg in messages:
            role = "user" if msg["role"] == "user" else "model"
            contents.append({
                "role": role,
                "parts": [{"text": msg["content"]}]
            })
        
        payload = {
            "contents": contents,
            "generationConfig": kwargs
        }
        
        response = requests.post(url, json=payload)
        response.raise_for_status()
        return response.json()
    
    def list_models(self) -> Dict[str, Any]:
        """List available models"""
        url = f"{self.base_url}?key={self.api_key}"
        response = requests.get(url)
        response.raise_for_status()
        return response.json()