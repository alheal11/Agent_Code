import requests
import json
import sys
from typing import List, Dict, Any, Optional
from .ollama_models import OllamaModels
from .ollama_model_select import select_model

class OllamaChat:
    def __init__(self, model: Optional[str] = None, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.model = model or select_model()
        if not self.model:
            print("No model selected. Exiting.")
            sys.exit(1)
        self.conversation_history: List[Dict[str, str]] = []
    
    def _make_request(self, endpoint: str, payload: Dict[Any, Any], stream: bool = False) -> Any:
        """Make HTTP request to Ollama API"""
        url = f"{self.api_url}/{endpoint}"
        try:
            response = requests.post(url, json=payload, stream=stream)
            response.raise_for_status()
            
            if stream:
                return response
            else:
                return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error making request to Ollama: {e}")
            return None
    
    def chat(self, message: str, stream: bool = True) -> Optional[str]:
        """Send a message to the model and get response"""
        # Add user message to history
        self.conversation_history.append({"role": "user", "content": message})
        
        payload = {
            "model": self.model,
            "messages": self.conversation_history,
            "stream": stream
        }
        
        if stream:
            return self._stream_response(payload)
        else:
            result = self._make_request("chat", payload, stream=False)
            if result:
                assistant_message = result.get('message', {}).get('content', '')
                self.conversation_history.append({"role": "assistant", "content": assistant_message})
                return assistant_message
            return None
    
    def _stream_response(self, payload: Dict[Any, Any]) -> Optional[str]:
        """Handle streaming response and print tokens as they arrive"""
        response = self._make_request("chat", payload, stream=True)
        if not response:
            return None
        
        full_response = ""
        print("Assistant: ", end="", flush=True)
        
        for line in response.iter_lines():
            if line:
                try:
                    data = json.loads(line.decode('utf-8'))
                    if 'message' in data and 'content' in data['message']:
                        content = data['message']['content']
                        print(content, end="", flush=True)
                        full_response += content
                    
                    # Check if done
                    if data.get('done', False):
                        break
                except json.JSONDecodeError:
                    print(f"Error decoding JSON: {line}")
                    continue
        
        print()  # New line after response
        # Add assistant response to history
        self.conversation_history.append({"role": "assistant", "content": full_response})
        return full_response
    
    def start_chat(self):
        """Start an interactive chat session"""
        print(f"Starting chat with model: {self.model}")
        print("Type 'exit' or 'quit' to end the conversation.")
        print("Type 'clear' to clear conversation history.")
        print("-" * 50)
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if user_input.lower() in ['exit', 'quit']:
                    print("Ending chat session.")
                    break
                
                if user_input.lower() == 'clear':
                    self.conversation_history = []
                    print("Conversation history cleared.")
                    continue
                
                if not user_input:
                    continue
                
                print("\nAssistant: ", end="", flush=True)
                self.chat(user_input, stream=True)
                
            except KeyboardInterrupt:
                print("\n\nChat session interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"\nAn error occurred: {e}")

def main():
    """Main function to run the chat"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Chat with Ollama models")
    parser.add_argument("-m", "--model", help="Model to use for chat")
    parser.add_argument("--no-stream", action="store_true", help="Disable streaming response")
    
    args = parser.parse_args()
    
    chat = OllamaChat(model=args.model)
    if args.no_stream:
        # Override chat method to not stream
        original_chat = chat.chat
        def non_stream_chat(message: str, stream: bool = True) -> Optional[str]:
            # Ignore stream parameter and force non-streaming
            return original_chat(message, stream=False)
        
        chat.chat = non_stream_chat
    
    chat.start_chat()

if __name__ == "__main__":
    main()