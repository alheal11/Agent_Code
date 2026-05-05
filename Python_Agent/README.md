# AI Agent System

An enterprise-grade AI agent system built with Python that supports multiple AI providers including Ollama, LM Studio, Gemini, and OpenRouter.

## Features

- Multi-provider support (Ollama, LM Studio, Gemini, OpenRouter)
- Interactive chat interface with streaming responses
- Model selection and management
- Live activity monitoring with thinking animations
- Professional terminal UI with logos and formatting
- Task execution and workflow automation capabilities
- Extensible architecture for adding new providers and skills

## Project Structure

```
Python_Agent/
├── Provider/
│   ├── Ollama/
│   │   ├── ollama_api.py
│   │   ├── ollama_models.py
│   │   ├── ollama_model_select.py
│   │   └── ollama_chat.py
│   ├── LM-Studio/
│   │   └── lmstudio_api.py
│   ├── Gemini/
│   │   └── gemini_api.py
│   └── Openrouter/
│       └── openrouter_api.py
├── Live_Act/
│   ├── live_work.py
│   └── terminal_ui.py
├── Tools/
├── Skills/
├── Identity/
├── Rules/
├── API/
├── MEMORY/
├── Agent_DB/
├── Sossial/
├── main.py
└── requirements.txt
```

## Installation

1. Clone or copy the Python_Agent directory to your local machine
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Main Application

```bash
python main.py --provider ollama --mode chat
```

### Available Arguments

- `--provider`: AI provider to use (ollama, lmstudio, gemini, openrouter)
- `--model`: Specific model to use (optional)
- `--mode`: Operation mode (chat, task, workflow)
- `--task`: Task to execute (in task mode)

### Ollama-Specific Usage

To use the Ollama chat interface directly:

```bash
python -m Provider.Ollama.ollama_chat --model llama2
```

Or run the interactive model selector:

```bash
python -m Provider.Ollama.ollama_model_select
```

## Requirements

- Python 3.7+
- Requests library
- Access to AI provider APIs (Ollama running locally, API keys for cloud services)

## Provider Setup

### Ollama
1. Install Ollama from https://ollama.ai/
2. Pull models: `ollama pull llama2`
3. Ollama runs on http://localhost:11434 by default

### LM Studio
1. Install LM Studio from https://lmstudio.ai/
2. Start the local server
3. Default endpoint: http://localhost:1234

### Gemini
1. Get API key from https://makersuite.google.com/app/apikey
2. Set GEMINI_API_KEY environment variable

### OpenRouter
1. Get API key from https://openrouter.ai/
2. Set OPENROUTER_API_KEY environment variable

## Extending the System

### Adding New Providers
1. Create a new directory under `Provider/` with the provider name
2. Implement the API interface following the pattern in existing providers
3. Add chat, model listing, and generation capabilities

### Adding Skills
1. Create skill modules in the `Skills/` directory
2. Follow the skill template pattern
3. Register skills in the skill registry

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.