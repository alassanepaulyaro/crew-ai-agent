# CrewAI Multi-Provider Agent

A flexible CrewAI-based AI agent system that supports multiple LLM providers: **Ollama** (local), **Groq** (cloud), and **OpenAI** (cloud).

## Features

- **Multi-Provider Support**: Easily switch between Ollama, Groq, and OpenAI
- **Two AI Agents**:
  - **Researcher**: Analyzes AI advancements and trends
  - **Writer**: Creates engaging content from research
- **Web Search Integration**: Uses SerperDevTool for internet searches
- **Sequential Task Processing**: Research followed by content creation

## Prerequisites

1. **Python 3.12+** installed
2. **Git** (optional, for version control)
3. **Provider-specific requirements**:
   - **Ollama**: Install from [https://ollama.ai](https://ollama.ai) and pull a model
   - **Groq**: Sign up at [https://console.groq.com](https://console.groq.com) for API key
   - **OpenAI**: Get API key from [https://platform.openai.com](https://platform.openai.com)

## Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd CrewAI-Agent
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   - Copy [.env.example](.env.example) to `.env`
   - Edit `.env` with your preferred settings

## Configuration

### Provider Selection

Edit the `.env` file to choose your LLM provider:

```env
# Choose one: ollama, groq, openai
LLM_PROVIDER=ollama
```

### Ollama Setup (Local - Free)

1. Install Ollama from [https://ollama.ai](https://ollama.ai)
2. Pull a model:
   ```bash
   ollama pull llama3.1:8b
   ```
3. Configure in `.env`:
   ```env
   LLM_PROVIDER=ollama
   OLLAMA_MODEL=llama3.1:8b
   OLLAMA_BASE_URL=http://localhost:11434
   ```

**Available models** (from your system):
- `llama3.1:8b` - Recommended for general use
- `mistral-nemo:latest` - Good for coding tasks
- `qwen3:14b` - Multilingual support
- `granite3.3:latest` - IBM's open model
- And many more!

### Groq Setup (Cloud - Free Tier)

1. Sign up at [https://console.groq.com](https://console.groq.com)
2. Get your API key from the dashboard
3. Configure in `.env`:
   ```env
   LLM_PROVIDER=groq
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_MODEL=llama3-70b-8192
   ```

**Popular models**:
- `llama3-70b-8192` - Most capable
- `mixtral-8x7b-32768` - Large context window
- `gemma-7b-it` - Efficient and fast

### OpenAI Setup (Cloud - Paid)

1. Get API key from [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Configure in `.env`:
   ```env
   LLM_PROVIDER=openai
   OPENAI_API_KEY=your_openai_api_key_here
   OPENAI_MODEL=gpt-4o-mini
   ```

**Popular models**:
- `gpt-4o-mini` - Cost-effective and fast
- `gpt-4o` - Most capable
- `gpt-4-turbo` - Balanced performance

### Optional: Serper API (Web Search)

To enable web search functionality:

1. Sign up at [https://serper.dev](https://serper.dev)
2. Get your free API key
3. Add to `.env`:
   ```env
   SERPER_API_KEY=your_serper_api_key_here
   ```

**Note**: Without a Serper API key, the agents will still work but won't be able to search the internet.

## Usage

### Running the Agent

```bash
python crew-ai-agent.py
```

### Switching Providers

Simply change the `LLM_PROVIDER` value in your `.env` file:

```bash
# Use Ollama (local)
LLM_PROVIDER=ollama

# Use Groq (fast, cloud)
LLM_PROVIDER=groq

# Use OpenAI (powerful, cloud)
LLM_PROVIDER=openai
```

No code changes needed!

## Project Structure

```
CrewAI-Agent/
├── crew-ai-agent.py      # Main application file
├── requirements.txt       # Python dependencies
├── .env                   # Your configuration (not in git)
├── .env.example           # Template configuration
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## How It Works

1. **Researcher Agent**:
   - Analyzes AI advancements in 2024
   - Uses web search tools (if Serper API key is provided)
   - Generates detailed research report

2. **Writer Agent**:
   - Takes the research report
   - Creates engaging blog post
   - Formats content for publication

## Example Output

```
Using Ollama with model: llama3.1:8b

==================================================
Starting CrewAI Research and Writing Task
==================================================

[Researcher Agent starts working...]
[Writer Agent creates blog post...]

==================================================
Final Result:
==================================================
[Your generated blog post appears here]
```

## Troubleshooting

### "ImportError: OPENAI_API_KEY is required"

- Make sure you've created a `.env` file (copy from `.env.example`)
- Set `LLM_PROVIDER` to your desired provider
- Ensure the corresponding API key is set

### "403 Client Error: Forbidden for url: https://google.serper.dev/search"

- The SerperDevTool requires a valid API key
- Get a free key at [https://serper.dev](https://serper.dev)
- Add it to `.env` as `SERPER_API_KEY=your_key_here`

### Ollama Connection Errors

- Make sure Ollama is running: `ollama serve`
- Verify the model is downloaded: `ollama list`
- Check the base URL in `.env` matches your Ollama instance

### Version Conflicts

If you see dependency conflicts, create a fresh virtual environment:
```bash
deactivate
rm -rf venv  # or: rmdir /s venv (Windows)
python -m venv venv
source venv/bin/activate  # or: venv\Scripts\activate (Windows)
pip install -r requirements.txt
```

## Customization

### Changing Agent Roles

Edit [crew-ai-agent.py](crew-ai-agent.py:53-69) to modify agent roles, goals, and backstories:

```python
researcher = Agent(
    role="Your Custom Role",
    goal="Your Custom Goal",
    backstory="Your Custom Backstory",
    verbose=True,
    tools=[SerperDevTool()],
    llm=llm,
)
```

### Adding New Tasks

Add new tasks in [crew-ai-agent.py](crew-ai-agent.py:71-81):

```python
task3 = Task(
    description="Your task description",
    expected_output="What you expect",
    agent=your_agent,
)
```

### Using Different Models

Change the model in `.env`:

```env
# Ollama models
OLLAMA_MODEL=mistral-nemo:latest
OLLAMA_MODEL=qwen3:14b

# Groq models
GROQ_MODEL=mixtral-8x7b-32768

# OpenAI models
OPENAI_MODEL=gpt-5-nano
```

## Contributing

Feel free to fork and submit pull requests!

## License

MIT License - See LICENSE file for details

## Resources

- [CrewAI Documentation](https://docs.crewai.com)
- [Ollama Models](https://ollama.ai/library)
- [Groq API Docs](https://console.groq.com/docs)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Serper API](https://serper.dev)
