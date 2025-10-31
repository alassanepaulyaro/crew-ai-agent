"""
Travel Agent with Ollama Models
Supports both local and cloud Ollama models
"""
from src.crew_ollama import TravelAgentCrewOllama, list_ollama_models

if __name__ == "__main__":
    print("="*60)
    print("TRAVEL AGENT - OLLAMA MODE")
    print("="*60)

    # Option 1: List available models and choose interactively
    print("\nListing available Ollama models...\n")

    # Interactive model selection
    crew = TravelAgentCrewOllama(interactive=True)

    # If you prefer to specify the model directly, use one of these instead:
    # crew = TravelAgentCrewOllama(model="llama3.1:8b")              # Local model
    # crew = TravelAgentCrewOllama(model="deepseek-v3.1:671b-cloud") # Cloud model
    # crew = TravelAgentCrewOllama(model="qwen3:14b")                # Local model
    # crew = TravelAgentCrewOllama(model="gpt-oss:120b-cloud")       # Cloud model

    # Travel parameters
    inputs = {
        "origin": "France, CDG",
        "destination": "New York, JFK",
        "age": 31,
        "hotel_location": "New Jersey",
        "flight_information": "DAC 1234, leaving at July 30th, 2025, 18:00",
        "trip_duration": "20 days",
    }

    print("\n🌍 Starting travel itinerary generation...")
    print(f"   From: {inputs['origin']}")
    print(f"   To: {inputs['destination']}")
    print(f"   Duration: {inputs['trip_duration']}")
    print()

    # Run the crew
    result = crew.crew().kickoff(inputs=inputs)

    print("\n" + "="*60)
    print("ITINERARY GENERATED")
    print("="*60)
    print(result)
