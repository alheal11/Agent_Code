import os
import sys
import time
from typing import Optional, List, Dict, Any
from datetime import datetime

class TerminalUI:
    def __init__(self):
        self.width = self._get_terminal_width()
        self.logo = """
    ____                _             _  _            _       
   |  _ \ _ __ ___   __| | ___  _ __ | || | __ _  ___| | __   
   | |_) | '__/ _ \ / _` |/ _ \| '_|| || |/ _` |/ __| |/ /   
   |  __/| | | (_) | (_| | (_) | |  |__   _| (_| | (__|   <   
   |_|   |_|  \___/ \__,_|\___/|_|     |_|  \__,_|\___|_|\_\   
                                                               
    """
    
    def _get_terminal_width(self) -> int:
        """Get terminal width or default to 80"""
        try:
            return os.get_terminal_size().columns
        except:
            return 80
    
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self, title: str = "AI Agent Terminal"):
        """Print header with logo and title"""
        self.clear_screen()
        print(self.logo)
        print("=" * self.width)
        print(f"{title:^{self.width}}")
        print("=" * self.width)
        print()
    
    def print_menu(self, options: List[str], title: str = "Main Menu"):
        """Print a menu with options"""
        self.print_header(title)
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")
        print()
        print("  0. Exit")
        print()
    
    def get_user_choice(self, max_options: int) -> int:
        """Get user choice from menu"""
        while True:
            try:
                choice = input(f"Enter your choice (0-{max_options}): ").strip()
                if choice.isdigit():
                    choice_int = int(choice)
                    if 0 <= choice_int <= max_options:
                        return choice_int
                print(f"Please enter a number between 0 and {max_options}")
            except KeyboardInterrupt:
                print("\nExiting...")
                return 0
            except Exception as e:
                print(f"Error: {e}")
    
    def print_message(self, message: str, msg_type: str = "info"):
        """Print a message with type indicator"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        type_symbols = {
            "info": "ℹ️",
            "success": "✅",
            "warning": "⚠️",
            "error": "❌",
            "thinking": "🤔"
        }
        symbol = type_symbols.get(msg_type, "ℹ️")
        print(f"[{timestamp}] {symbol} {message}")
    
    def print_thinking(self, message: str = "Thinking"):
        """Print a thinking message"""
        self.print_message(message, "thinking")
    
    def print_success(self, message: str):
        """Print a success message"""
        self.print_message(message, "success")
    
    def print_warning(self, message: str):
        """Print a warning message"""
        self.print_message(message, "warning")
    
    def print_error(self, message: str):
        """Print an error message"""
        self.print_message(message, "error")
    
    def print_info(self, message: str):
        """Print an info message"""
        self.print_message(message, "info")
    
    def display_chat(self, messages: List[Dict[str, str]]):
        """Display chat messages"""
        print("\n" + "=" * self.width)
        print("CHAT HISTORY")
        print("=" * self.width)
        for msg in messages:
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            timestamp = msg.get("timestamp", datetime.now().strftime("%H:%M:%S"))
            
            if role == "user":
                print(f"[{timestamp}] 👤 You: {content}")
            elif role == "assistant":
                print(f"[{timestamp}] 🤖 Assistant: {content}")
            else:
                print(f"[{timestamp}] ❓ {role}: {content}")
        print("=" * self.width)
    
    def get_input(self, prompt: str = "You: ") -> str:
        """Get input from user"""
        try:
            return input(prompt).strip()
        except KeyboardInterrupt:
            return "exit"
        except Exception:
            return ""
    
    def print_divider(self, char: str = "-"):
        """Print a divider line"""
        print(char * self.width)
    
    def print_centered(self, text: str):
        """Print centered text"""
        print(f"{text:^{self.width}}")

def demo_ui():
    """Demo the terminal UI"""
    ui = TerminalUI()
    
    # Demo header
    ui.print_header("AI Agent System Demo")
    
    # Demo menu
    options = [
        "Start Chat Session",
        "View Available Models",
        "System Settings",
        "View Logs",
        "Run Diagnostics"
    ]
    ui.print_menu(options, "Main Control Panel")
    
    # Demo messages
    ui.print_info("System initialized successfully")
    ui.print_success("Connected to Ollama API")
    ui.print_warning("Low memory warning: 85% usage")
    ui.print_error("Failed to connect to external API")
    ui.print_thinking("Processing request...")
    
    # Demo chat display
    sample_messages = [
        {"role": "user", "content": "Hello, how are you?", "timestamp": "10:30:00"},
        {"role": "assistant", "content": "I'm doing well! How can I assist you today?", "timestamp": "10:30:05"},
        {"role": "user", "content": "What's the weather like?", "timestamp": "10:30:10"},
        {"role": "assistant", "content": "I don't have access to real-time weather data.", "timestamp": "10:30:15"}
    ]
    
    ui.print_divider()
    ui.display_chat(sample_messages)
    
    # Get user input
    user_input = ui.get_input("\nYou: ")
    ui.print_info(f"You entered: {user_input}")

if __name__ == "__main__":
    demo_ui()