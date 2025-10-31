from src.crew import TravelAgentCrew

if __name__ == "__main__":
    # Replace with your inputs, it will automatically interpolate any tasks and agents information
    inputs = {
        "origin": "France, CDG",
        "destination": "New York, JFK",
        "age": 31,
        "hotel_location": "New Jersey",
        "flight_information": "DAC 1234, leaving at July 30th, 2025, 18:00",
        "trip_duration": "20 days",
    }

    result = TravelAgentCrew().crew().kickoff(inputs=inputs)
    print(result)
