"""Travel Agent Crew Implementation"""
import sys
from pathlib import Path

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


@CrewBase
class TravelAgentCrew:
    """Travel Agent Crew for creating personalized travel itineraries"""

    # Paths are relative to the project root, not this file
    agents_config = str(Path(__file__).parent.parent / "config" / "agents.yml")
    tasks_config = str(Path(__file__).parent.parent / "config" / "tasks.yml")

    def __init__(self):
        """Initialize the crew with search tools"""
        self.search_tool = SerperDevTool()
        self.scrape_tool = ScrapeWebsiteTool()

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
