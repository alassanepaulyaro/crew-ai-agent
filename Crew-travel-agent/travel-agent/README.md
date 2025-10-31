# Travel Agent - CrewAI Multi-Agent System

A sophisticated CrewAI-powered travel planning application that uses multiple specialized AI agents working together to create personalized, comprehensive travel itineraries. The system orchestrates three intelligent agents to research activities, find restaurants, and compile detailed day-by-day plans.

## Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Requirements](#requirements)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Agents](#agents)
- [Tasks](#tasks)
- [Output Format](#output-format)
- [Customization](#customization)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Multi-Agent Collaboration**: Three specialized AI agents work together sequentially to create comprehensive travel plans
- **Personalized Activity Planning**: AI agent researches activities and events matching traveler interests and age group
- **Restaurant & Location Scout**: Finds highly-rated restaurants, dining experiences, and scenic locations
- **Itinerary Compilation**: Compiles all information into a structured day-by-day travel plan with Pydantic validation
- **Multi-Provider Support**: Works with various LLM providers (OpenAI, Anthropic, etc.) through CrewAI
- **Web Search Integration**: Uses SerperDev API for real-time web searches and recommendations
- **Structured Output**: Returns validated Pydantic models with detailed itinerary information
- **Customizable Configuration**: Easy-to-modify YAML files for agent behaviors and task definitions

## Architecture

The system follows a sequential processing model where agents collaborate in order:

```
User Input → Activity Planner → Restaurant Scout → Itinerary Compiler → Final Output
```

### Agent Workflow

1. **Activity Planner** researches and finds activities matching traveler preferences
2. **Restaurant Scout** finds dining options and scenic locations
3. **Itinerary Compiler** organizes everything into a structured day-by-day plan

## Requirements

- **Python**: 3.10, 3.11, 3.12, or 3.13 (Python 3.14+ not supported by CrewAI)
- **CrewAI**: >= 1.0.0
- **API Keys**:
  - LLM Provider API key (OpenAI, Anthropic, etc.)
  - SerperDev API key for web search functionality

## Installation

### Why uv?

This project uses **`uv`** - an extremely fast Python package installer and resolver written in Rust by Astral (creators of Ruff).

**Benefits:**
- ⚡ **10-100x faster** than pip
- 🔒 **Reliable**: Creates `uv.lock` for reproducible builds
- 💾 **Efficient**: Smart caching reduces download times
- 🔄 **Compatible**: Drop-in replacement for pip
- 📦 **Modern**: Built-in virtual environment management

**Install uv** (if not already installed):
```bash
# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# With pip
pip install uv
```

### Option 1: Using uv (Recommended - Fast!)

If you have `uv` installed (recommended for speed):

```bash
# Navigate to project directory
cd Crew-travel-agent/travel-agent

# Install dependencies with uv
uv pip install -e .

# OR sync from lock file
uv sync
```

### Option 2: Using pip (Traditional Method)

If you prefer traditional pip:

```bash
# Navigate to project directory
cd Crew-travel-agent/travel-agent

# Install dependencies
pip install -e .
```

### Option 3: Using Pre-configured Virtual Environment

A Python 3.11 virtual environment is already set up:

```bash
# Navigate to project
cd Crew-travel-agent/travel-agent

# Activate the virtual environment
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # Linux/Mac

# Install/update dependencies if needed
uv pip install -e .  # Recommended
# OR
pip install -e .     # Traditional
```

## Configuration

### 1. Environment Variables

Create a `.env` file in the project root (see `.env.example`):

```bash
# Required: LLM API key (example for OpenAI)
OPENAI_API_KEY=sk-your-api-key-here

# Required: Search API key
SERPER_API_KEY=your-serper-api-key

# Optional: Model selection
OPENAI_MODEL_NAME=gpt-4-turbo-preview

# Optional: Temperature for responses
OPENAI_TEMPERATURE=0.7
```

### 2. Get API Keys

**OpenAI API Key**:
- Sign up at https://platform.openai.com/
- Navigate to API Keys section
- Create new secret key

**SerperDev API Key**:
- Sign up at https://serper.dev/
- Get your free API key (2,500 free searches)
- Add to `.env` file

### 3. Alternative LLM Providers

CrewAI supports multiple providers. Update your `.env`:

```bash
# For Anthropic Claude
ANTHROPIC_API_KEY=your-anthropic-key

# For Azure OpenAI
AZURE_OPENAI_API_KEY=your-azure-key
AZURE_OPENAI_ENDPOINT=your-endpoint
```

## Usage

### Basic Usage

1. **Set up environment variables** (see Configuration section)

2. **Update travel parameters** in `src/main.py`:

```python
inputs = {
    "origin": "France, CDG",
    "destination": "New York, JFK",
    "age": 31,
    "hotel_location": "New Jersey",
    "flight_information": "DAC 1234, leaving at July 30th, 2025, 18:00",
    "trip_duration": "20 days",
}
```

3. **Run the travel agent**:

```bash
# With activated virtual environment
python src/main.py

# OR without activating venv (Windows)
venv\Scripts\python.exe src\main.py

# OR on Linux/Mac
venv/bin/python src/main.py
```

### Advanced Usage

**Programmatic Usage**:

```python
from src.crew import TravelAgentCrew

# Create crew instance
travel_crew = TravelAgentCrew()

# Define your travel parameters
trip_details = {
    "origin": "Paris, CDG",
    "destination": "Tokyo, NRT",
    "age": 28,
    "hotel_location": "Shibuya",
    "flight_information": "AF 275, departing Dec 15, 2025, 14:00",
    "trip_duration": "10 days",
}

# Execute the crew
result = travel_crew.crew().kickoff(inputs=trip_details)

# Access structured output
print(f"Itinerary Name: {result.name}")
for day in result.day_plans:
    print(f"Date: {day.date}")
    for activity in day.activities:
        print(f"  - {activity.name} at {activity.location}")
```

## Project Structure

```
travel-agent/
├── src/                         # Source package
│   ├── __init__.py              #   Package initialization
│   └── crew.py                  #   TravelAgentCrew implementation
├── config/                      # Configuration files
│   ├── agents.yml               #   Agent configurations (roles, goals, backstories)
│   └── tasks.yml                #   Task definitions (descriptions, outputs)
├── venv/                        # Virtual environment (Python 3.11)
├── crew-travel-base.py          # Pydantic data models (Activity, DayPlan, Itinerary)
├── main.py                      # Main entry point with example inputs
├── .env                         # Environment variables (create from .env.example)
├── .env.example                 # Example environment configuration
├── .gitignore                   # Git ignore patterns
├── .python-version              # Python version specification (3.11)
├── pyproject.toml               # Project dependencies and metadata
├── uv.lock                      # uv dependency lock file (ensures reproducible builds)
└── README.md                    # This comprehensive documentation
```

**Note**: The `uv.lock` file ensures all developers get the exact same dependency versions. Commit this file to version control!

## Agents

### 1. Activity Planner
- **Role**: Activity Planner
- **Goal**: Research and find activities and events matching traveler interests and age group
- **Tools**: SerperDevTool (web search), ScrapeWebsiteTool (content extraction)
- **Backstory**: Skilled at creating personalized itineraries catering to specific preferences and demographics

### 2. Restaurant Scout
- **Role**: Restaurant Scout
- **Goal**: Find highly-rated restaurants, dining experiences, and scenic locations
- **Tools**: SerperDevTool (web search), ScrapeWebsiteTool (content extraction)
- **Backstory**: Food lover who knows the best spots for delightful culinary experiences and picturesque locations

### 3. Itinerary Compiler
- **Role**: Itinerary Compiler
- **Goal**: Compile all researched information into comprehensive day-by-day itinerary
- **Tools**: None (focuses on organization and compilation)
- **Backstory**: Detail-oriented organizer who creates coherent and enjoyable travel plans

## Tasks

### 1. Personalized Activity Planning Task
**Description**: Research cool things to do at destination focusing on activities matching traveler's interests and age

**Input Variables**:
- `origin`: Departure city and airport
- `destination`: Destination city and airport
- `age`: Traveler's age
- `hotel_location`: Hotel/accommodation location
- `flight_information`: Flight details
- `trip_duration`: Length of trip

**Expected Output**: List of recommended activities for each day with names, locations, descriptions, suitability explanations, reviews, and ratings

### 2. Restaurant & Scenic Location Scout Task
**Description**: Find highly-rated restaurants and dining experiences, recommend scenic locations and fun activities

**Expected Output**: List of recommended restaurants, scenic locations, and activities with names, addresses, cuisine types, descriptions, and ratings

### 3. Itinerary Compilation Task
**Description**: Compile all research into comprehensive day-by-day itinerary integrating flights, hotels, activities, and dining

**Expected Output**: Detailed `Itinerary` object (Pydantic model) with:
- Creative itinerary name
- Day-by-day plans with activities and restaurants
- Hotel information
- Flight details

## Output Format

The system returns a structured `Itinerary` Pydantic model:

```python
class Activity(BaseModel):
    name: str                           # Activity name
    location: str                       # Activity location
    description: str                    # What the activity involves
    date: str                           # When to do it
    cuisine: str                        # Type of cuisine (for restaurants)
    why_its_suitable: str              # Why it matches traveler preferences
    reviews: Optional[List[str]]       # User reviews
    rating: Optional[float]            # Rating score

class DayPlan(BaseModel):
    date: str                           # Date of the day
    activities: List[Activity]         # Activities for this day
    restaurants: List[str]             # Restaurant names
    flight: Optional[str]              # Flight info if applicable

class Itinerary(BaseModel):
    name: str                           # Creative itinerary name
    day_plans: List[DayPlan]           # All daily plans
    hotel: str                          # Hotel information
```

## Customization

### Modifying Agent Behavior

Edit `config/agents.yml`:

```yaml
personalized_activity_planner:
  role: Your Custom Role
  goal: Your custom goal
  backstory: Your custom backstory
```

### Modifying Task Definitions

Edit `config/tasks.yml`:

```yaml
personalized_activity_planning_task:
  description: >
    Your custom task description with {variable} interpolation
  expected_output: >
    Your expected output description
```

### Changing LLM Models

In your code or environment:

```python
import os
os.environ["OPENAI_MODEL_NAME"] = "gpt-4-turbo-preview"
```

### Adding More Agents

1. Add agent definition in `config/agents.yml`
2. Add agent method in `src/crew.py`:
```python
@agent
def your_new_agent(self) -> Agent:
    return Agent(
        config=self.agents_config["your_new_agent"],
        tools=[...],
        verbose=True,
    )
```
3. Add corresponding task in `config/tasks.yml`
4. Add task method in `src/crew.py`

## Troubleshooting

### Common Issues

**1. Python Version Error**
```
ERROR: Could not find a version that satisfies the requirement crewai
```
**Solution**: Use Python 3.10-3.13. Create a virtual environment with compatible Python version.

**2. API Key Not Found**
```
Error: OPENAI_API_KEY not found
```
**Solution**: Create `.env` file with your API keys or set environment variables.

**3. Import Error**
```
ModuleNotFoundError: No module named 'crewai'
```
**Solution**: Install dependencies:
- With uv: `uv pip install -e .` (recommended)
- With pip: `pip install -e .`

**4. Config Files Not Found**
```
WARNING: File not found: config/agents.yml
```
**Solution**: Ensure you're running from the project root directory where `config/` folder exists.

**5. Encoding Errors (Windows)**
```
UnicodeEncodeError: 'charmap' codec can't encode character
```
**Solution**: This is cosmetic (emoji display issue). The code works fine. Ignore the warning.

### Debug Mode

Enable verbose logging:

```python
# In src/main.py
result = TravelAgentCrew().crew().kickoff(inputs=inputs)
```

The `verbose=True` in agent definitions enables detailed logging.

### Getting Help

- **CrewAI Documentation**: https://docs.crewai.com/
- **CrewAI GitHub**: https://github.com/joaomdmoura/crewAI
- **SerperDev Docs**: https://serper.dev/docs

## Performance Tips

1. **Use GPT-4 for best results**: GPT-3.5 may produce less detailed itineraries
2. **Adjust temperature**: Lower (0.3-0.5) for factual, higher (0.7-0.9) for creative
3. **Be specific in inputs**: More detailed input = better personalized output
4. **Monitor API costs**: Track OpenAI and Serper usage
5. **Cache results**: Save good itineraries to avoid regenerating

## Example Output

```json
{
  "name": "New York Adventure: 20 Days of Big Apple Magic",
  "day_plans": [
    {
      "date": "July 30, 2025",
      "activities": [
        {
          "name": "Statue of Liberty & Ellis Island Tour",
          "location": "Liberty Island, New York Harbor",
          "description": "Iconic landmark and immigration museum",
          "date": "July 30, 2025",
          "cuisine": "N/A",
          "why_its_suitable": "Perfect introduction to NYC history for 31-year-old",
          "reviews": ["Amazing experience!", "Must-see attraction"],
          "rating": 4.8
        }
      ],
      "restaurants": ["Joe's Pizza", "Katz's Delicatessen"],
      "flight": "DAC 1234, arriving July 30, 2025, 18:00"
    }
  ],
  "hotel": "Courtyard Marriott, New Jersey - Modern hotel with NYC views"
}
```

## License

MIT

## Acknowledgments

- Built with [CrewAI](https://www.crewai.com/) framework
- Search powered by [SerperDev](https://serper.dev/)
- LLM capabilities by OpenAI, Anthropic, and other providers

---

**Happy Traveling!** ✈️ Let AI agents plan your perfect trip!
