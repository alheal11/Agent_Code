from .ollama_models import OllamaModels
from typing import Optional

def select_model_interactive() -> str:
    """Interactive model selection"""
    models = OllamaModels()
    available_models = models.get_model_names()
    
    if not available_models:
        print("No models found. Please pull models first.")
        return ""
    
    print("Available models:")
    for i, model in enumerate(available_models, 1):
        print(f"{i}. {model}")
    
    while True:
        try:
            choice = input(f"Select model (1-{len(available_models)}) or enter model name: ").strip()
            
            # If user entered a number
            if choice.isdigit():
                index = int(choice) - 1
                if 0 <= index < len(available_models):
                    return available_models[index]
                else:
                    print("Invalid selection. Please try again.")
            # If user entered a model name
            elif choice in available_models:
                return choice
            else:
                print("Model not found. Please try again.")
        except KeyboardInterrupt:
            print("\nSelection cancelled.")
            return ""
        except Exception as e:
            print(f"Error: {e}")
            return ""

def select_model(model_name: Optional[str] = None) -> str:
    """Select model - either interactive or by name"""
    if model_name:
        models = OllamaModels()
        if model_name in models.get_model_names():
            return model_name
        else:
            print(f"Model '{model_name}' not found. Available models: {models.get_model_names()}")
            return select_model_interactive()
    else:
        result = select_model_interactive()
        return result if result else ""