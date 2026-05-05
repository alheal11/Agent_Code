#!/usr/bin/env python3
"""
Main entry point for the AI Agent System
"""

import sys
import os
import argparse
from typing import Optional

# Add the project root to the path so we can import modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def setup_environment():
    """Setup the environment for the agent system"""
    print("🔧 Setting up AI Agent System...")
    
    # Check if we're in the right directory
    if not os.path.exists("Provider"):
        print("❌ Error: Please run this script from the Python_Agent directory")
        sys.exit(1)
    
    print("✅ Environment setup complete")

def show_banner():
    """Display the system banner"""
    banner = """
    ███╗   ███╗ █████╗ ███╗   ██╗██╗   ██╗███████╗
    ████╗ ████║██╔══██╗████╗  ██║██║   ██║██╔════╝
    ██╔████╔██║███████║██╔██╗ ██║██║   ██║███████╗
    ██║╚██╔╝██║██╔══██║██║╚██╗██║██║   ██║╚════██║
    ██║ ╚═╝ ██║██║  ██║██║ ╚████║╚██████╔╝███████║
    ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚══════╝
    
    AI Agent System - Enterprise Intelligence Platform
    """
    print(banner)

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="AI Agent System - Enterprise Intelligence Platform")
    parser.add_argument("--provider", choices=["ollama", "lmstudio", "gemini", "openrouter"], 
                       default="ollama", help="AI provider to use")
    parser.add_argument("--model", help="Specific model to use")
    parser.add_argument("--mode", choices=["chat", "task", "workflow"], 
                       default="chat", help="Operation mode")
    parser.add_argument("--task", help="Task to execute (in task mode)")
    
    args = parser.parse_args()
    
    show_banner()
    setup_environment()
    
    print(f"🚀 Starting AI Agent System...")
    print(f"   Provider: {args.provider}")
    print(f"   Mode: {args.mode}")
    if args.model:
        print(f"   Model: {args.model}")
    if args.task:
        print(f"   Task: {args.task}")
    print()
    
    # Route to appropriate mode
    if args.mode == "chat":
        run_chat_mode(args.provider, args.model)
    elif args.mode == "task":
        run_task_mode(args.provider, args.model, args.task)
    elif args.mode == "workflow":
        run_workflow_mode(args.provider, args.model)

def run_chat_mode(provider: str, model: Optional[str]):
    """Run interactive chat mode"""
    print(f"💬 Starting chat mode with {provider} provider...")
    
    if provider == "ollama":
        from Provider.Ollama.ollama_chat import main as ollama_main
        sys.argv = ["ollama_chat.py"]  # Reset argv for the subcommand
        if model:
            sys.argv.extend(["-m", model])
        ollama_main()
    elif provider == "lmstudio":
        print("🔧 LM Studio chat mode - implementation pending")
    elif provider == "gemini":
        print("🔧 Gemini chat mode - implementation pending")
    elif provider == "openrouter":
        print("🔧 OpenRouter chat mode - implementation pending")

def run_task_mode(provider: str, model: Optional[str], task: Optional[str]):
    """Run task execution mode"""
    print(f"🎯 Starting task mode with {provider} provider...")
    if task:
        print(f"   Executing task: {task}")
    else:
        print("   No task specified")
    print("🔧 Task mode implementation pending")

def run_workflow_mode(provider: str, model: Optional[str]):
    """Run workflow automation mode"""
    print(f"⚙️  Starting workflow mode with {provider} provider...")
    print("🔧 Workflow mode implementation pending")

if __name__ == "__main__":
    main()