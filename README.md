# CrewAI Multi-Agent Systems - Portfolio

A comprehensive collection of **production-ready CrewAI multi-agent systems** demonstrating AI orchestration, multi-provider LLM support, and real-world applications from simple to advanced implementations.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![CrewAI](https://img.shields.io/badge/CrewAI-1.0%2B-green.svg)](https://www.crewai.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📋 Repository Overview

This repository showcases **two distinct CrewAI implementations** ranging from simple research automation to advanced travel planning, each demonstrating different aspects of multi-agent collaboration and LLM provider integration.

### Quick Navigation

- **[Multi-Provider Agent →](#1-crewai-multi-provider-agent)** Simple 2-agent research & writing system
- **[Travel Agent →](#2-crewai-travel-agent)** Advanced 3-agent travel planning system

---

## 1. CrewAI Multi-Provider Agent

> **Simple research and writing agent with flexible LLM provider selection**

**Location**: [`Crew-ai-agent/`](Crew-ai-agent/)

### Overview

A straightforward 2-agent system demonstrating CrewAI basics with seamless provider switching between Ollama (local), Groq (cloud), and OpenAI (cloud). Perfect for learning CrewAI fundamentals and testing different LLM providers.

### Key Features

- 🔄 **Multi-Provider Support** - Switch between Ollama, Groq, and OpenAI via config
- 🤖 **2 Specialized Agents**:
  - **Researcher**: Analyzes AI advancements and trends using web search
  - **Writer**: Creates engaging blog posts from research findings
- 🌐 **Web Search Integration** - SerperDevTool for real-time internet research
- 💰 **Free Options** - Run locally with Ollama or use Groq's free tier
- ⚡ **Simple Setup** - Single Python file, minimal configuration

### Quick Start

```bash
cd Crew-ai-agent

# Setup
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure (.env file)
cp .env.example .env
# Set LLM_PROVIDER=ollama (or groq/openai)

# Run
python crew-ai-agent.py
```

### Architecture

```
User Topic → Researcher Agent → Research Report → Writer Agent → Blog Post
```

### Available LLM Providers

| Provider | Type | Cost | Speed | Setup |
|----------|------|------|-------|-------|
| **Ollama** | Local | Free | Fast | Install Ollama + pull model |
| **Groq** | Cloud | Free tier | Very Fast | API key required |
| **OpenAI** | Cloud | Paid | Medium | API key required |

### Use Cases

- Blog post generation
- Research automation
- Content summarization
- Testing different LLM providers
- Learning CrewAI basics

### Documentation

📖 **[Full Documentation →](Crew-ai-agent/README.md)** (280 lines)

**Covers**: Installation, provider setup (Ollama/Groq/OpenAI), configuration, usage, troubleshooting, customization

---

## 2. CrewAI Travel Agent

> **Advanced multi-agent travel planning system with comprehensive Ollama integration**

**Location**: [`Crew-travel-agent/travel-agent/`](Crew-travel-agent/travel-agent/)

### Overview

A sophisticated 3-agent system demonstrating advanced CrewAI capabilities with structured output, Pydantic validation, and extensive Ollama support (18+ models). Production-ready with comprehensive testing and 1000+ lines of documentation.

### Key Features

- 🎯 **3 Specialized Agents**:
  - **Activity Planner**: Researches activities matching traveler interests/age
  - **Restaurant Scout**: Finds dining experiences and scenic locations
  - **Itinerary Compiler**: Organizes everything into structured day-by-day plans
- 🦙 **Full Ollama Support**:
  - 18+ models (10 local + 8 cloud)
  - Interactive model selection menu
  - Automatic cloud/local detection
- 📊 **Structured Output**: Validated Pydantic models (Activity, DayPlan, Itinerary)
- ⚡ **Ultra-Fast Setup**: uv package manager (10-100x faster than pip)
- 🧪 **Comprehensive Testing**: Full test suites (test-main.py, test-ollama.py)
- 🌐 **Multi-Provider**: OpenAI, Anthropic, Ollama (local + cloud)
- 📚 **Production-Ready**: Error handling, logging, extensive documentation

### Quick Start

```bash
cd Crew-travel-agent/travel-agent

# Fast setup with uv (recommended)
pip install uv
uv pip install -e .

# Configure (.env file)
cp .env.example .env
# Add your API keys

# Run with OpenAI/Anthropic
python main.py

# OR run with Ollama (free, 18+ models)
python main-ollama.py  # Interactive model selection
```

### Architecture

```
User Input (origin, destination, dates, preferences)
    ↓
Activity Planner Agent (researches activities)
    ↓
Restaurant Scout Agent (finds restaurants & locations)
    ↓
Itinerary Compiler Agent (creates structured itinerary)
    ↓
Pydantic Output (validated Itinerary model)
```

### Supported Ollama Models

#### Local Models (10) - Free
- `llama3.1:8b` (4.9GB) - Recommended for general use
- `qwen3:14b` (9.3GB) - Very capable, good balance
- `gemma3:12b` (8.1GB) - Google's model
- `mistral-nemo:latest` (7.1GB) - Fast and efficient
- `granite3.3:latest` (4.9GB) - IBM's model
- `codellama:13b` (7.4GB) - Code-focused
- And 4 more...

#### Cloud Models (8) - Paid
- `deepseek-v3.1:671b-cloud` - Most powerful (671B params)
- `qwen3-coder:480b-cloud` - Best for structured output
- `gpt-oss:120b-cloud` - Strong performance
- `kimi-k2:1t-cloud` - 1 trillion parameters
- And 4 more...

### Output Structure

```python
Itinerary(
    name="20 Days of Big Apple Magic",
    day_plans=[
        DayPlan(
            date="July 30, 2025",
            activities=[
                Activity(
                    name="Statue of Liberty Tour",
                    location="Liberty Island",
                    description="...",
                    cuisine="N/A",
                    rating=4.8
                )
            ],
            restaurants=["Joe's Pizza", "Katz's Deli"],
            flight="DAC 1234, arriving 18:00"
        )
    ],
    hotel="Courtyard Marriott, New Jersey"
)
```

### Testing

Comprehensive test suites included:

```bash
# Test OpenAI/Anthropic mode
python test-main.py
# ✓ Environment check
# ✓ Crew initialization
# ✓ Structure validation (3 agents, 3 tasks)
# ✓ Full execution with output validation

# Test Ollama mode
python test-ollama.py
# ✓ Ollama connection
# ✓ Model initialization (llama3.1:8b)
# ✓ Crew execution
# ✓ Pydantic output validation
```

### Use Cases

- Personalized travel itinerary generation
- Multi-destination trip planning
- Activity recommendations by age/interests
- Restaurant discovery and curation
- Day-by-day schedule optimization
- Complex multi-agent workflows

### Documentation

📖 **Main Documentation**:
- **[README.md](Crew-travel-agent/travel-agent/README.md)** (600+ lines) - Complete guide
- **[README-Ollama.md](Crew-travel-agent/travel-agent/README-Ollama.md)** (420+ lines) - Ollama-specific guide
- **[CHANGELOG.md](Crew-travel-agent/CHANGELOG.md)** - Version history

**Total**: 1,000+ lines of comprehensive documentation

---

## 🆚 Project Comparison

| Feature | Multi-Provider Agent | Travel Agent |
|---------|---------------------|--------------|
| **Complexity** | ⭐ Simple | ⭐⭐⭐ Advanced |
| **Agents** | 2 (Researcher + Writer) | 3 (Activity Planner + Restaurant Scout + Itinerary Compiler) |
| **Output Type** | Text (blog post) | Structured (Pydantic models) |
| **LLM Providers** | 3 (Ollama, Groq, OpenAI) | 5+ (OpenAI, Anthropic, Ollama local, Ollama cloud, Groq) |
| **Ollama Models** | Any local model | 18+ models (10 local + 8 cloud) with menu selection |
| **Testing** | Manual testing | Automated test suites (2 files) |
| **Documentation** | 280 lines | 1,000+ lines (3 files) |
| **Package Manager** | pip | uv (10-100x faster) + pip |
| **Configuration** | Simple .env | .env + YAML configs |
| **Free Options** | ✅ Ollama local, Groq free tier | ✅ Ollama local (10 models) |
| **Production Ready** | ⭐⭐ Demo/Learning | ⭐⭐⭐⭐⭐ Production |
| **Best For** | Learning, Prototyping, Testing | Production, Complex Workflows |

---

## 🚀 Installation & Setup

### System Requirements

- **Python**: 3.10+ (Travel Agent), 3.12+ (Multi-Provider Agent)
- **RAM**: 8GB minimum, 16GB recommended for local models
- **Storage**: 5-10GB for Ollama models (if using local)

### Quick Setup Comparison

#### Multi-Provider Agent (Simple)
```bash
cd Crew-ai-agent
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env: Set LLM_PROVIDER=ollama
python crew-ai-agent.py
```

#### Travel Agent (Advanced)
```bash
cd Crew-travel-agent/travel-agent
pip install uv  # One-time install
uv pip install -e .  # 10-100x faster
cp .env.example .env
# Add API keys or use Ollama (free)
python main-ollama.py  # Interactive Ollama
# OR
python main.py  # OpenAI/Anthropic
```

---

## 🎓 Learning Path

### Beginners - Start Here

**[Multi-Provider Agent →](Crew-ai-agent/)**
- ✅ Simple 2-agent system
- ✅ Easy provider switching
- ✅ Single file implementation
- ✅ Clear code structure
- ✅ Quick to understand

**Estimated Time**: 1-2 hours to understand and customize

### Intermediate/Advanced

**[Travel Agent →](Crew-travel-agent/travel-agent/)**
- ✅ Complex 3-agent orchestration
- ✅ Structured data with Pydantic
- ✅ Multiple provider integration
- ✅ Testing infrastructure
- ✅ Production patterns

**Estimated Time**: 3-5 hours to master all features

---

## 💰 Cost & Performance

### Free Options (Recommended for Development)

| Provider | Location | Speed | Quality | Setup |
|----------|----------|-------|---------|-------|
| **Ollama Local** | Your machine | Fast | Good | Install + download model |
| **Groq** | Cloud | Very Fast | Good | Sign up for API key (free tier) |

### Paid Options (Best for Production)

| Provider | Cost/1M tokens | Speed | Quality | Best Model |
|----------|---------------|-------|---------|------------|
| **OpenAI** | $0.15-$30 | Medium | Excellent | GPT-4, GPT-4-turbo |
| **Anthropic** | $3-$15 | Medium | Excellent | Claude 3.5 Sonnet |
| **Ollama Cloud** | $2-$10 | Medium | Very Good | deepseek-v3.1:671b |

---

## 📦 Project Structure

```
CrewAI-Agent/
├── README.md                              # This file
├── .gitignore
│
├── Crew-ai-agent/                         # PROJECT 1: Simple Multi-Provider
│   ├── crew-ai-agent.py                   # Main implementation (single file)
│   ├── requirements.txt                   # pip dependencies
│   ├── .env.example                       # Configuration template
│   └── README.md                          # Documentation (280 lines)
│
└── Crew-travel-agent/                     # PROJECT 2: Advanced Travel Agent
    ├── CHANGELOG.md                       # Version history
    └── travel-agent/
        ├── src/                           # Source code
        │   ├── __init__.py
        │   ├── crew.py                    # Standard implementation
        │   └── crew_ollama.py             # Ollama implementation
        ├── config/                        # YAML configurations
        │   ├── agents.yml                 # Agent definitions
        │   └── tasks.yml                  # Task definitions
        ├── venv/                          # Python 3.11 virtual environment
        ├── main.py                        # OpenAI/Anthropic entry point
        ├── main-ollama.py                 # Ollama entry (18+ models)
        ├── test-main.py                   # Test suite (OpenAI/Anthropic)
        ├── test-ollama.py                 # Test suite (Ollama)
        ├── crew-travel-base.py            # Pydantic models
        ├── pyproject.toml                 # Project metadata v0.2.0
        ├── uv.lock                        # Dependency lock (188 packages)
        ├── README.md                      # Main docs (600+ lines)
        └── README-Ollama.md               # Ollama guide (420+ lines)
```

---

## 🛠️ Technology Stack

### Core Frameworks
- **[CrewAI](https://www.crewai.com/)** - Multi-agent orchestration
- **[LiteLLM](https://litellm.ai/)** - Universal LLM interface
- **[Pydantic](https://docs.pydantic.dev/)** - Data validation (Travel Agent)

### LLM Providers

#### Local (Free)
- **[Ollama](https://ollama.com/)** - 100+ models available
  - Multi-Provider Agent: Any model
  - Travel Agent: 10 curated models (llama3.1:8b, qwen3:14b, etc.)

#### Cloud (Free Tier)
- **[Groq](https://console.groq.com/)** - Ultra-fast inference (3 models)

#### Cloud (Paid)
- **[OpenAI](https://platform.openai.com/)** - GPT-4, GPT-3.5-turbo
- **[Anthropic](https://www.anthropic.com/)** - Claude 3.5, Claude 3
- **[Ollama Cloud](https://ollama.com/cloud)** - 8 powerful cloud models

### Tools & Services
- **[uv](https://github.com/astral-sh/uv)** - Ultra-fast package manager (Travel Agent)
- **[SerperDev](https://serper.dev/)** - Web search API (2,500 free searches/month)
- **[python-dotenv](https://pypi.org/project/python-dotenv/)** - Environment management

---

## 🧪 Testing & Quality

### Multi-Provider Agent
- Manual testing by running and observing output
- Provider switching validation

### Travel Agent
- **test-main.py**: Comprehensive test suite
  - Environment validation
  - Crew initialization check
  - Structure validation (3 agents, 3 tasks)
  - Full execution with Pydantic validation
  - Exit codes for CI/CD integration

- **test-ollama.py**: Ollama-specific tests
  - Connection validation
  - Model initialization
  - Execution testing
  - Output structure validation

**Test Execution**:
```bash
cd Crew-travel-agent/travel-agent
python test-main.py      # Tests OpenAI/Anthropic
python test-ollama.py    # Tests Ollama integration
```

---

## 📚 Complete Documentation

### Multi-Provider Agent
- **[README.md](Crew-ai-agent/README.md)** (280 lines)
  - Installation & setup
  - Provider configuration (Ollama, Groq, OpenAI)
  - Usage guide
  - Troubleshooting
  - Customization

### Travel Agent
- **[README.md](Crew-travel-agent/travel-agent/README.md)** (600+ lines)
  - What's New section
  - Installation (uv + pip)
  - Configuration (all providers)
  - Usage examples
  - Architecture details
  - Agent & task descriptions
  - Testing guide
  - Troubleshooting
  - Performance tips

- **[README-Ollama.md](Crew-travel-agent/travel-agent/README-Ollama.md)** (420+ lines)
  - Ollama installation
  - 18 supported models (detailed)
  - Local vs cloud setup
  - Interactive selection
  - Configuration examples
  - Model recommendations

- **[CHANGELOG.md](Crew-travel-agent/CHANGELOG.md)**
  - Recent updates (2025-10-31)
  - Feature additions
  - Bug fixes
  - Dependency changes

**Total Documentation**: 1,300+ lines

---

## 🎯 Use Cases by Project

### Multi-Provider Agent
✅ Blog post generation
✅ Research automation
✅ Content summarization
✅ LLM provider testing
✅ Learning CrewAI basics
✅ Rapid prototyping

### Travel Agent
✅ Personalized travel itinerary generation
✅ Multi-destination trip planning
✅ Activity recommendations by age/interest
✅ Restaurant discovery and curation
✅ Day-by-day schedule optimization
✅ Complex multi-agent workflows
✅ Production travel applications

---

## 🔑 API Keys & Setup

### Free Options (No Credit Card)
- **Ollama**: No API key needed (local models)
- **Groq**: Free tier with API key - [Sign up →](https://console.groq.com/)
- **SerperDev**: 2,500 free searches/month - [Sign up →](https://serper.dev/)

### Paid Options
- **OpenAI**: $5 minimum - [Get key →](https://platform.openai.com/api-keys)
- **Anthropic**: $5 minimum - [Get key →](https://console.anthropic.com/)
- **Ollama Cloud**: Pay-per-use - [Get key →](https://ollama.com/cloud)

### Example .env Configuration

```env
# === Multi-Provider Agent ===
LLM_PROVIDER=ollama  # or groq, openai

# Ollama
OLLAMA_MODEL=llama3.1:8b
OLLAMA_BASE_URL=http://localhost:11434

# Groq
GROQ_API_KEY=your-groq-key
GROQ_MODEL=llama3-70b-8192

# OpenAI
OPENAI_API_KEY=your-openai-key
OPENAI_MODEL=gpt-4o-mini

# === Travel Agent (Additional) ===
# Anthropic
ANTHROPIC_API_KEY=your-anthropic-key

# Ollama Cloud
OLLAMA_API_KEY=your-ollama-cloud-key

# Web Search (Both Projects)
SERPER_API_KEY=your-serper-key
```

---

## 🚦 Getting Started Guide

### Step 1: Choose Your Project
- **New to CrewAI?** → Start with [Multi-Provider Agent](Crew-ai-agent/)
- **Need production system?** → Start with [Travel Agent](Crew-travel-agent/travel-agent/)

### Step 2: Setup Environment
- Install Python 3.10+ (or 3.12+ for Multi-Provider)
- Clone or download this repository
- Choose your LLM provider (Ollama recommended for free start)

### Step 3: Install Dependencies
```bash
# Multi-Provider Agent
cd Crew-ai-agent && pip install -r requirements.txt

# Travel Agent (fast)
cd Crew-travel-agent/travel-agent && pip install uv && uv pip install -e .
```

### Step 4: Configure
```bash
# Copy example env file
cp .env.example .env

# Edit with your settings
# Minimum: Set LLM_PROVIDER=ollama (free)
```

### Step 5: Run
```bash
# Multi-Provider Agent
python crew-ai-agent.py

# Travel Agent
python main-ollama.py  # Interactive Ollama
# OR
python main.py  # OpenAI/Anthropic
```

### Step 6: Explore & Customize
- Modify agent roles and tasks
- Try different LLM providers
- Adjust output formats
- Build your own use cases

---

## 🤝 Contributing

Contributions welcome! This repository demonstrates:
- Multi-agent system design patterns
- LLM provider integration strategies
- Production-ready code organization
- Comprehensive testing approaches
- Documentation best practices

**Ways to contribute**:
- Report bugs or issues
- Suggest improvements
- Add new agent examples
- Improve documentation
- Share use cases

---

## 📄 License

MIT License - Free to use for personal and commercial projects

---

## 🌟 Highlights

**Why This Repository?**

✅ **Progression**: Learn from simple (Multi-Provider) to advanced (Travel Agent)
✅ **Multi-Provider**: 5+ LLM providers supported across projects
✅ **Free Options**: Run completely free with Ollama or Groq
✅ **Production Ready**: Travel Agent includes testing, validation, error handling
✅ **Well Documented**: 1,300+ lines of comprehensive documentation
✅ **Best Practices**: Modern Python, type hints, structured outputs
✅ **Extensible**: Easy to customize for your specific needs

---

## 🔗 External Resources

### CrewAI Framework
- [Official Website](https://www.crewai.com/)
- [Documentation](https://docs.crewai.com/)
- [GitHub Repository](https://github.com/joaomdmoura/crewAI)

### LLM Providers
- [Ollama](https://ollama.com/) - Local models
- [Ollama Cloud](https://ollama.com/cloud) - Cloud models
- [Groq](https://console.groq.com/) - Fast cloud inference
- [OpenAI](https://platform.openai.com/) - GPT models
- [Anthropic](https://www.anthropic.com/) - Claude models

### Tools & APIs
- [uv Package Manager](https://github.com/astral-sh/uv)
- [SerperDev API](https://serper.dev/)
- [LiteLLM Docs](https://litellm.ai/)
- [Pydantic](https://docs.pydantic.dev/)

---

**Built with CrewAI** | **Multi-Provider LLM Support** | **Production Ready**
