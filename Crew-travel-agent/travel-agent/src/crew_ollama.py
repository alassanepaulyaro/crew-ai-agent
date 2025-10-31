"""Travel Agent Crew Implementation with Ollama Support"""
import sys
import os
import subprocess
import json
from pathlib import Path
from typing import Optional, List, Dict

# Add parent directory to path to import crew-travel-base
sys.path.insert(0, str(Path(__file__).parent.parent))

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool, ScrapeWebsiteTool

# Import the Pydantic models from crew-travel-base
try:
    from crew_travel_base import Activity, DayPlan, Itinerary
except ImportError:
    # Fallback if naming is different
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "crew_travel_base",
        Path(__file__).parent.parent / "crew-travel-base.py"
    )
    crew_travel_base = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(crew_travel_base)
    Activity = crew_travel_base.Activity
    DayPlan = crew_travel_base.DayPlan
    Itinerary = crew_travel_base.Itinerary


class OllamaModelSelector:
    """Helper class to list and select Ollama models"""

    @staticmethod
    def get_available_models() -> List[Dict[str, str]]:
        """
        Get list of available Ollama models (both local and cloud)

        Returns:
            List of dicts with 'name', 'id', 'size', and 'type' (local/cloud)
        """
        try:
            result = subprocess.run(
                ['ollama', 'list'],
                capture_output=True,
                text=True,
                check=True
            )

            models = []
            lines = result.stdout.strip().split('\n')[1:]  # Skip header

            for line in lines:
                parts = line.split()
                if len(parts) >= 4:
                    name = parts[0]
                    model_id = parts[1]
                    size = parts[2]

                    # Determine if cloud or local based on size
                    model_type = "cloud" if size == "-" or ":cloud" in name else "local"

                    models.append({
                        'name': name,
                        'id': model_id,
                        'size': size,
                        'type': model_type
                    })

            return models
        except subprocess.CalledProcessError as e:
            print(f"Error running 'ollama list': {e}")
            return []
        except FileNotFoundError:
            print("Ollama CLI not found. Please install Ollama: https://ollama.com/")
            return []

    @staticmethod
    def display_models(models: List[Dict[str, str]]) -> None:
        """Display available models in a formatted table"""
        if not models:
            print("No Ollama models available.")
            return

        print("\n" + "="*80)
        print("AVAILABLE OLLAMA MODELS")
        print("="*80)
        print(f"{'#':<4} {'NAME':<30} {'TYPE':<10} {'SIZE':<15}")
        print("-"*80)

        for idx, model in enumerate(models, 1):
            name = model['name']
            model_type = model['type'].upper()
            size = model['size']
            print(f"{idx:<4} {name:<30} {model_type:<10} {size:<15}")

        print("="*80)
        print(f"Total: {len(models)} models ({sum(1 for m in models if m['type'] == 'local')} local, "
              f"{sum(1 for m in models if m['type'] == 'cloud')} cloud)")
        print("="*80 + "\n")

    @staticmethod
    def select_model_interactive() -> Optional[str]:
        """
        Interactive model selection

        Returns:
            Selected model name or None
        """
        models = OllamaModelSelector.get_available_models()

        if not models:
            return None

        OllamaModelSelector.display_models(models)

        while True:
            try:
                choice = input("Select model number (or 'q' to quit): ").strip()

                if choice.lower() == 'q':
                    return None

                idx = int(choice) - 1
                if 0 <= idx < len(models):
                    selected = models[idx]
                    print(f"\n✓ Selected: {selected['name']} ({selected['type']})")
                    return selected['name']
                else:
                    print(f"Invalid selection. Please choose 1-{len(models)}")
            except ValueError:
                print("Please enter a valid number or 'q' to quit")
            except KeyboardInterrupt:
                print("\nSelection cancelled")
                return None


@CrewBase
class TravelAgentCrewOllama:
    """
    Travel Agent Crew with Ollama LLM Support

    Supports both local and cloud Ollama models:
    - Local models: Downloaded and running on your machine
    - Cloud models: Running on Ollama Cloud (requires API key)

    Environment Variables:
        OLLAMA_MODEL: Specific model to use (e.g., 'llama3.1:8b', 'deepseek-v3.1:671b-cloud')
        OLLAMA_BASE_URL: Ollama server URL (default: http://localhost:11434)
        OLLAMA_API_KEY: Required for cloud models (get from https://ollama.com/cloud)
    """

    # Paths are relative to the project root, not this file
    agents_config = str(Path(__file__).parent.parent / "config" / "agents.yml")
    tasks_config = str(Path(__file__).parent.parent / "config" / "tasks.yml")

    def __init__(self, model: Optional[str] = None, interactive: bool = False):
        """
        Initialize the crew with Ollama LLM

        Args:
            model: Specific Ollama model to use (e.g., 'llama3.1:8b', 'deepseek-v3.1:671b-cloud')
                   If None, uses OLLAMA_MODEL env var or prompts for selection if interactive=True
            interactive: If True, prompts user to select model from available list
        """
        self.search_tool = SerperDevTool()
        self.scrape_tool = ScrapeWebsiteTool()

        # Determine which model to use
        if interactive and not model:
            model = OllamaModelSelector.select_model_interactive()
            if not model:
                print("No model selected. Using default.")

        self.model_name = model or os.getenv("OLLAMA_MODEL", "llama3.1:8b")
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

        # Check if it's a cloud model
        self.is_cloud = ":cloud" in self.model_name or "-cloud" in self.model_name

        # Set environment variables for CrewAI/LiteLLM to use
        # CrewAI will automatically pick these up when initializing agents
        os.environ["OPENAI_MODEL_NAME"] = f"ollama/{self.model_name}"
        os.environ["OPENAI_API_BASE"] = self.base_url
        os.environ["OPENAI_API_KEY"] = "ollama"  # Dummy key required by litellm

        # For cloud models, set the actual API key if available
        if self.is_cloud:
            api_key = os.getenv("OLLAMA_API_KEY")
            if api_key:
                os.environ["OLLAMA_API_KEY"] = api_key
            else:
                print("WARNING: Using cloud model but OLLAMA_API_KEY not set!")
                print("Get your API key from: https://ollama.com/cloud")

        print(f"\n{'='*60}")
        print(f"Initialized Travel Agent Crew with Ollama")
        print(f"  Model: {self.model_name}")
        print(f"  Type: {'Cloud' if self.is_cloud else 'Local'}")
        print(f"  Base URL: {self.base_url}")
        print(f"{'='*60}\n")

    @agent
    def personalized_activity_planner(self) -> Agent:
        """Agent responsible for planning personalized activities"""
        return Agent(
            config=self.agents_config["personalized_activity_planner"],
            tools=[self.search_tool, self.scrape_tool],
            verbose=True,
        )

    @agent
    def restaurant_scout(self) -> Agent:
        """Agent responsible for finding restaurants and scenic locations"""
        return Agent(
            config=self.agents_config["restaurant_scout"],
            tools=[self.search_tool, self.scrape_tool],
            verbose=True,
        )

    @agent
    def itinerary_compiler(self) -> Agent:
        """Agent responsible for compiling the final itinerary"""
        return Agent(
            config=self.agents_config["itinerary_compiler"],
            verbose=True,
        )

    @task
    def personalized_activity_planning_task(self) -> Task:
        """Task for planning personalized activities"""
        return Task(
            config=self.tasks_config["personalized_activity_planning_task"],
            agent=self.personalized_activity_planner(),
        )

    @task
    def restaurant_scenic_location_scout_task(self) -> Task:
        """Task for finding restaurants and scenic locations"""
        return Task(
            config=self.tasks_config["restaurant_scenic_location_scout_task"],
            agent=self.restaurant_scout(),
        )

    @task
    def itinerary_compilation_task(self) -> Task:
        """Task for compiling the final itinerary"""
        return Task(
            config=self.tasks_config["itinerary_compilation_task"],
            agent=self.itinerary_compiler(),
            output_pydantic=Itinerary,
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Travel Agent crew"""
        return Crew(
            agents=self.agents,  # Automatically populated by @agent decorated methods
            tasks=self.tasks,    # Automatically populated by @task decorated methods
            process=Process.sequential,
            verbose=True,
        )


# Convenience function for quick model listing
def list_ollama_models():
    """List all available Ollama models"""
    models = OllamaModelSelector.get_available_models()
    OllamaModelSelector.display_models(models)
    return models


if __name__ == "__main__":
    """
    Example usage:

    # List available models
    python src/crew-ollama.py

    # Or import and use
    from src.crew_ollama import TravelAgentCrewOllama, list_ollama_models

    # List models
    list_ollama_models()

    # Interactive selection
    crew = TravelAgentCrewOllama(interactive=True)

    # Or specify model directly
    crew = TravelAgentCrewOllama(model="llama3.1:8b")
    crew = TravelAgentCrewOllama(model="deepseek-v3.1:671b-cloud")
    """
    print("Available Ollama Models:")
    list_ollama_models()
