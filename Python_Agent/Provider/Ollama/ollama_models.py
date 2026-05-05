import requests
from typing import List, Dict, Any
from .ollama_api import OllamaAPI

class OllamaModels:
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.api = OllamaAPI(base_url)
    
    def get_available_models(self) -> List[Dict[str, Any]]:
        """Get list of available models with details"""
        try:
            response = self.api.list_models()
            models = response.get('models', [])
            
            # Format model information
            formatted_models = []
            for model in models:
                formatted_models.append({
                    'name': model.get('name', ''),
                    'size': model.get('size', 0),
                    'modified_at': model.get('modified_at', ''),
                    'digest': model.get('digest', '')
                })
            
            return formatted_models
        except Exception as e:
            print(f"Error fetching models: {e}")
            return []
    
    def get_model_names(self) -> List[str]:
        """Get just the model names"""
        models = self.get_available_models()
        return [model['name'] for model in models]
    
    def is_model_available(self, model_name: str) -> bool:
        """Check if a specific model is available"""
        return model_name in self.get_model_names()
    
    def get_model_details(self, model_name: str) -> Dict[str, Any]:
        """Get details for a specific model"""
        models = self.get_available_models()
        for model in models:
            if model['name'] == model_name:
                return model
        return {}