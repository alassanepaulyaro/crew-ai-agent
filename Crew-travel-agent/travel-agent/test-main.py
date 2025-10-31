"""
Test script for main.py (OpenAI/Anthropic version)
Tests the TravelAgentCrew with standard LLM providers
"""
import os
import sys
from src.crew import TravelAgentCrew

def check_environment():
    """Check if required environment variables are set"""
    print("="*60)
    print("ENVIRONMENT CHECK")
    print("="*60)

    required_vars = {
        "LLM Provider": ["OPENAI_API_KEY", "ANTHROPIC_API_KEY"],
        "Search API": ["SERPER_API_KEY"]
    }

    missing = []
    found = []

    # Check LLM provider (at least one required)
    llm_found = False
    for key in required_vars["LLM Provider"]:
        if os.getenv(key):
            found.append(key)
            llm_found = True
        else:
            missing.append(key)

    if not llm_found:
        print("\nERROR: No LLM provider API key found!")
        print("Please set at least one of:")
        for key in required_vars["LLM Provider"]:
            print(f"  - {key}")
        return False

    # Check Search API (required)
    if not os.getenv("SERPER_API_KEY"):
        print("\nERROR: SERPER_API_KEY not found!")
        print("Get your free API key at: https://serper.dev/")
        return False
    else:
        found.append("SERPER_API_KEY")

    print("\nFound API keys:")
    for key in found:
        print(f"  [OK] {key}")

    if missing:
        print("\nOptional keys not set:")
        for key in missing:
            if key not in required_vars["LLM Provider"] or not llm_found:
                print(f"  - {key}")

    print("\n" + "="*60)
    return True

def test_crew_initialization():
    """Test if TravelAgentCrew can be initialized"""
    print("\nTEST 1: Crew Initialization")
    print("-" * 60)

    try:
        crew = TravelAgentCrew()
        print("[PASS] TravelAgentCrew initialized successfully")
        return True
    except Exception as e:
        print(f"[FAIL] Failed to initialize TravelAgentCrew: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_crew_structure():
    """Test if crew has required agents and tasks"""
    print("\nTEST 2: Crew Structure")
    print("-" * 60)

    try:
        crew = TravelAgentCrew()
        crew_obj = crew.crew()

        # Check agents
        print(f"Agents: {len(crew_obj.agents)}")
        for i, agent in enumerate(crew_obj.agents, 1):
            print(f"  {i}. {agent.role}")

        # Check tasks
        print(f"Tasks: {len(crew_obj.tasks)}")
        for i, task in enumerate(crew_obj.tasks, 1):
            print(f"  {i}. {task.description[:50]}...")

        if len(crew_obj.agents) == 3 and len(crew_obj.tasks) == 3:
            print("[PASS] Crew structure is correct (3 agents, 3 tasks)")
            return True
        else:
            print(f"[FAIL] Unexpected crew structure: {len(crew_obj.agents)} agents, {len(crew_obj.tasks)} tasks")
            return False

    except Exception as e:
        print(f"[FAIL] Failed to create crew: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_crew_execution():
    """Test crew execution with sample inputs"""
    print("\nTEST 3: Crew Execution")
    print("-" * 60)

    try:
        crew = TravelAgentCrew()

        # Test inputs
        inputs = {
            "origin": "France, CDG",
            "destination": "New York, JFK",
            "age": 31,
            "hotel_location": "New Jersey",
            "flight_information": "DAC 1234, leaving at July 30th, 2025, 18:00",
            "trip_duration": "20 days",
        }

        print("Travel Parameters:")
        for key, value in inputs.items():
            print(f"  - {key}: {value}")

        print("\nStarting crew execution...")
        print("(This may take several minutes depending on the model)")
        print("-" * 60)

        result = crew.crew().kickoff(inputs=inputs)

        print("\n" + "="*60)
        print("EXECUTION COMPLETED SUCCESSFULLY")
        print("="*60)

        # Verify result structure
        # Check if result has required attributes (works for both Pydantic models and raw output)
        has_name = hasattr(result, 'name') or (isinstance(result, dict) and 'name' in result)
        has_day_plans = hasattr(result, 'day_plans') or (isinstance(result, dict) and 'day_plans' in result)

        if has_name and has_day_plans:
            # Extract values (works for both object attributes and dict keys)
            name = result.name if hasattr(result, 'name') else result['name']
            day_plans = result.day_plans if hasattr(result, 'day_plans') else result['day_plans']
            hotel = result.hotel if hasattr(result, 'hotel') else result.get('hotel', 'N/A')

            print(f"\nItinerary Name: {name}")
            print(f"Number of Days: {len(day_plans)}")
            print(f"Hotel: {hotel}")

            # Show first day details
            if day_plans:
                first_day = day_plans[0]
                date = first_day.date if hasattr(first_day, 'date') else first_day.get('date', 'N/A')
                activities = first_day.activities if hasattr(first_day, 'activities') else first_day.get('activities', [])
                restaurants = first_day.restaurants if hasattr(first_day, 'restaurants') else first_day.get('restaurants', [])

                print(f"\nFirst Day ({date}):")
                print(f"  Activities: {len(activities)}")
                if activities:
                    first_activity_name = activities[0].name if hasattr(activities[0], 'name') else activities[0].get('name', 'N/A')
                    print(f"  First Activity: {first_activity_name}")
                print(f"  Restaurants: {len(restaurants)}")

            print("\n[PASS] Crew execution successful with valid output structure")
            return True
        else:
            print("\n[FAIL] Result does not have expected structure")
            print(f"Result type: {type(result)}")
            print(f"Result: {str(result)[:500]}...")  # Show first 500 chars
            return False

    except Exception as e:
        print(f"\n[FAIL] Crew execution failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("TRAVEL AGENT CREW - STANDARD MODE TEST")
    print("Testing with OpenAI/Anthropic LLM providers")
    print("="*60)

    # Check environment
    if not check_environment():
        print("\n[FAIL] Environment check failed!")
        print("\nTo fix:")
        print("1. Copy .env.example to .env")
        print("2. Add your API keys to .env")
        print("3. Run this test again")
        return 1

    # Run tests
    tests = [
        ("Crew Initialization", test_crew_initialization),
        ("Crew Structure", test_crew_structure),
        ("Crew Execution", test_crew_execution),
    ]

    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except KeyboardInterrupt:
            print("\n\n[WARNING] Test interrupted by user")
            return 130
        except Exception as e:
            print(f"\n[FAIL] Test '{name}' failed with unexpected error: {e}")
            results.append((name, False))

    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status}: {name}")

    print("\n" + "="*60)
    print(f"Results: {passed}/{total} tests passed")
    print("="*60)

    if passed == total:
        print("\n[SUCCESS] All tests passed! The crew is working correctly.")
        return 0
    else:
        print(f"\n[ERROR] {total - passed} test(s) failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
