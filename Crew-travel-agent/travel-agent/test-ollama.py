"""
Quick test of Ollama integration with direct model specification
"""
from src.crew_ollama import TravelAgentCrewOllama

if __name__ == "__main__":
    print("="*60)
    print("TRAVEL AGENT - OLLAMA TEST MODE")
    print("="*60)

    # Direct model specification (no interactive mode)
    print("\nInitializing with llama3.1:8b...\n")
    crew = TravelAgentCrewOllama(model="llama3.1:8b")

    # Simple travel parameters
    inputs = {
        "origin": "France, CDG",
        "destination": "New York, JFK",
        "age": 31,
        "hotel_location": "New Jersey",
        "flight_information": "DAC 1234, leaving at July 30th, 2025, 18:00",
        "trip_duration": "20 days",
    }

    print("\nStarting travel itinerary generation...")
    print(f"From: {inputs['origin']}")
    print(f"To: {inputs['destination']}")
    print(f"Duration: {inputs['trip_duration']}\n")

    # Run the crew
    try:
        result = crew.crew().kickoff(inputs=inputs)

        print("\n" + "="*60)
        print("ITINERARY GENERATED")
        print("="*60)
        print(result)
    except Exception as e:
        print(f"\nError occurred: {e}")
        import traceback
        traceback.print_exc()
