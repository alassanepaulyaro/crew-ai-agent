# Travel Agent with Ollama Support

Complete guide for running the Travel Agent with Ollama models (both local and cloud).

## Table of Contents

- [Overview](#overview)
- [Supported Models](#supported-models)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Model Selection](#model-selection)
- [Cloud vs Local Models](#cloud-vs-local-models)
- [Examples](#examples)
- [Troubleshooting](#troubleshooting)

## Overview

The Travel Agent now supports **Ollama** - allowing you to run powerful LLMs either:
- **Locally** on your machine (free, private, no API costs)
- **Cloud** via Ollama Cloud (fast, no local GPU needed)

### Benefits of Ollama

✅ **Free Local Models** - No API costs for local models
✅ **Privacy** - Your data stays on your machine
✅ **Cloud Option** - Use powerful cloud models when needed
✅ **Easy Model Switching** - Choose from 20+ models
✅ **Fast** - Optimized inference engine

## Supported Models

Based on your `ollama list` output, you have:

### Cloud Models (No Local Storage)
- `kimi-k2:1t-cloud` - Kimi K2 1T cloud model
- `minimax-m2:cloud` - Minimax M2 cloud model
- `glm-4.6:cloud` - GLM 4.6 cloud model
- `qwen3-vl:235b-cloud` - Qwen3 Vision-Language 235B
- `deepseek-v3.1:671b-cloud` - DeepSeek V3.1 671B (very powerful)
- `gpt-oss:20b-cloud` - GPT-OSS 20B cloud
- `gpt-oss:120b-cloud` - GPT-OSS 120B cloud
- `qwen3-coder:480b-cloud` - Qwen3 Coder 480B

### Local Models (Downloaded)
- `llama3.1:8b` - Meta Llama 3.1 8B (4.9 GB) - **Recommended for local**
- `qwen3:14b` - Qwen3 14B (9.3 GB)
- `granite3.3:latest` - IBM Granite 3.3 (4.9 GB)
- `codellama:13b` - Code Llama 13B (7.4 GB)
- `gemma3:12b` - Google Gemma3 12B (8.1 GB)
- `mistral-nemo:latest` - Mistral Nemo (7.1 GB)
- `gpt-oss:20b` - GPT-OSS 20B (13 GB)
- `gpt-oss:latest` - GPT-OSS latest (13 GB)

### Embedding Models
- `mxbai-embed-large:latest` - MxBai embeddings (669 MB)
- `embeddinggemma:latest` - Google Gemma embeddings (621 MB)

## Installation

### 1. Install Ollama

If not already installed:

**Windows:**
```bash
# Download and install from:
https://ollama.com/download/windows
```

**macOS:**
```bash
# Download from: https://ollama.com/download/mac
# OR use Homebrew:
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### 2. Pull Models (Optional)

For local models, pull them first:

```bash
# Recommended for travel agent (good balance of speed/quality)
ollama pull llama3.1:8b

# Or other models:
ollama pull qwen3:14b
ollama pull mistral-nemo
ollama pull deepseek-v3.1:671b-cloud  # Cloud model (no download)
```

### 3. Verify Installation

```bash
# List available models
ollama list

# Test a model
ollama run llama3.1:8b "Hello!"
```

## Configuration

### Environment Variables

Add to your `.env` file:

```bash
# =============================================================================
# Ollama Configuration
# =============================================================================

# Specify which model to use (optional - can select interactively)
OLLAMA_MODEL=llama3.1:8b

# Ollama server URL (default: http://localhost:11434)
OLLAMA_BASE_URL=http://localhost:11434

# For cloud models, add your API key
OLLAMA_API_KEY=your-ollama-cloud-api-key  # Get from https://ollama.com/cloud

# Search API (still required for web search)
SERPER_API_KEY=your-serper-api-key
```

### Ollama Cloud API Key

For cloud models (`*:cloud` suffix), you need an API key:

1. Go to https://ollama.com/cloud
2. Sign up/login
3. Generate an API key
4. Add to `.env` as `OLLAMA_API_KEY`

## Usage

### Method 1: Interactive Model Selection (Recommended)

```bash
cd Crew-travel-agent/travel-agent
python main-ollama.py
```

This will:
1. List all available models (local + cloud)
2. Let you select by number
3. Run the travel agent with selected model

**Example output:**
```
================================================================================
AVAILABLE OLLAMA MODELS
================================================================================
#    NAME                           TYPE       SIZE
--------------------------------------------------------------------------------
1    kimi-k2:1t-cloud               CLOUD      -
2    minimax-m2:cloud               CLOUD      -
3    deepseek-v3.1:671b-cloud       CLOUD      -
4    llama3.1:8b                    LOCAL      4.9 GB
5    qwen3:14b                      LOCAL      9.3 GB
================================================================================
Total: 5 models (2 local, 3 cloud)
================================================================================

Select model number (or 'q' to quit): 4

✓ Selected: llama3.1:8b (local)
```

### Method 2: Specify Model in Code

Edit `main-ollama.py`:

```python
# For local model
crew = TravelAgentCrewOllama(model="llama3.1:8b")

# For cloud model
crew = TravelAgentCrewOllama(model="deepseek-v3.1:671b-cloud")

# For interactive selection
crew = TravelAgentCrewOllama(interactive=True)
```

### Method 3: Environment Variable

Set in `.env`:
```bash
OLLAMA_MODEL=llama3.1:8b
```

Then run:
```python
crew = TravelAgentCrewOllama()  # Uses env var
```

## Model Selection

### Recommended Models for Travel Agent

#### Best for Quality (Cloud)
```bash
OLLAMA_MODEL=deepseek-v3.1:671b-cloud  # Extremely powerful, requires API key
OLLAMA_MODEL=qwen3-vl:235b-cloud       # Great for multi-modal
OLLAMA_MODEL=gpt-oss:120b-cloud        # Large model, good reasoning
```

#### Best for Speed (Local)
```bash
OLLAMA_MODEL=llama3.1:8b               # Fast, 4.9GB, good quality
OLLAMA_MODEL=mistral-nemo:latest       # Fast, 7.1GB, good for tasks
OLLAMA_MODEL=granite3.3:latest         # Fast, 4.9GB, IBM model
```

#### Best for Coding/Detailed Planning
```bash
OLLAMA_MODEL=qwen3-coder:480b-cloud    # Cloud, excellent for structured output
OLLAMA_MODEL=codellama:13b             # Local, 7.4GB, good for structured tasks
OLLAMA_MODEL=qwen3:14b                 # Local, 9.3GB, very capable
```

### Performance Comparison

| Model | Type | Size | Speed | Quality | Cost |
|-------|------|------|-------|---------|------|
| `llama3.1:8b` | Local | 4.9GB | ⚡⚡⚡ | ⭐⭐⭐ | Free |
| `qwen3:14b` | Local | 9.3GB | ⚡⚡ | ⭐⭐⭐⭐ | Free |
| `mistral-nemo` | Local | 7.1GB | ⚡⚡⚡ | ⭐⭐⭐ | Free |
| `deepseek-v3.1:671b-cloud` | Cloud | - | ⚡⚡ | ⭐⭐⭐⭐⭐ | Paid |
| `gpt-oss:120b-cloud` | Cloud | - | ⚡⚡ | ⭐⭐⭐⭐⭐ | Paid |

## Cloud vs Local Models

### Local Models

**Pros:**
- ✅ Free (no API costs)
- ✅ Private (data stays local)
- ✅ Works offline
- ✅ No rate limits

**Cons:**
- ❌ Requires disk space
- ❌ Slower on CPU (faster with GPU)
- ❌ Smaller models = lower quality

**Requirements:**
- Disk space: 5-15 GB per model
- RAM: 8-16 GB recommended
- GPU: Optional but significantly faster

### Cloud Models

**Pros:**
- ✅ No local storage needed
- ✅ Very powerful models (100B+ parameters)
- ✅ Fast inference
- ✅ No GPU needed

**Cons:**
- ❌ Requires API key
- ❌ Costs money
- ❌ Requires internet
- ❌ Data sent to cloud

**Requirements:**
- OLLAMA_API_KEY from https://ollama.com/cloud
- Internet connection

## Examples

### Example 1: Quick Start with Local Model

```python
from src.crew_ollama import TravelAgentCrewOllama

# Use default local model (llama3.1:8b)
crew = TravelAgentCrewOllama()

inputs = {
    "origin": "France, CDG",
    "destination": "New York, JFK",
    "age": 31,
    "hotel_location": "New Jersey",
    "flight_information": "DAC 1234, July 30th, 2025, 18:00",
    "trip_duration": "20 days",
}

result = crew.crew().kickoff(inputs=inputs)
print(result)
```

### Example 2: Use Powerful Cloud Model

```python
from src.crew_ollama import TravelAgentCrewOllama

# Use DeepSeek V3.1 671B cloud model
crew = TravelAgentCrewOllama(model="deepseek-v3.1:671b-cloud")

# ... rest same as above
```

### Example 3: List and Choose Model

```python
from src.crew_ollama import list_ollama_models

# List all available models
models = list_ollama_models()

# Output shows:
# - Model name
# - Type (LOCAL/CLOUD)
# - Size
```

### Example 4: Interactive Selection

```bash
# Run the Ollama main file
python main-ollama.py

# Select from list when prompted
```

## Troubleshooting

### Issue: "Ollama CLI not found"

**Solution:**
```bash
# Install Ollama first
# Windows: https://ollama.com/download/windows
# Mac: https://ollama.com/download/mac
# Linux: curl -fsSL https://ollama.com/install.sh | sh
```

### Issue: "Model not found"

**Solution:**
```bash
# Pull the model first
ollama pull llama3.1:8b

# Or choose a different model from your list
ollama list
```

### Issue: "Connection refused to localhost:11434"

**Solution:**
```bash
# Start Ollama server
ollama serve

# Or check if running:
curl http://localhost:11434
```

### Issue: Cloud model fails without API key

**Solution:**
```bash
# Get API key from https://ollama.com/cloud
# Add to .env:
OLLAMA_API_KEY=your-api-key-here
```

### Issue: Model is slow

**Solutions:**
1. **Use smaller model**: `llama3.1:8b` instead of `qwen3:14b`
2. **Use cloud model**: `deepseek-v3.1:671b-cloud`
3. **Use GPU**: Ollama automatically uses GPU if available
4. **Close other apps**: Free up RAM

### Issue: Out of memory

**Solutions:**
1. Use smaller model (8B instead of 14B)
2. Close other applications
3. Use cloud model (no local memory needed)

## Performance Tips

1. **For Fastest Results**: Use `llama3.1:8b` locally or any cloud model
2. **For Best Quality**: Use `deepseek-v3.1:671b-cloud` or `gpt-oss:120b-cloud`
3. **For Cost-Free**: Use local models like `llama3.1:8b` or `qwen3:14b`
4. **For Balance**: Use `mistral-nemo:latest` (good speed + quality, local)

## Resources

- **Ollama Website**: https://ollama.com/
- **Ollama Cloud**: https://ollama.com/cloud
- **Ollama Docs**: https://docs.ollama.com/
- **Model Library**: https://ollama.com/library
- **GitHub**: https://github.com/ollama/ollama

---

**Happy traveling with Ollama! 🚀✈️**
