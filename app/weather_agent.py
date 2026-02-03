# app/weather_agent.py
def get_weather(location: str):
    """Fetches weather for a given location."""
    # In a real app, this would be: return requests.get(...)
    # For testing, we just define the interface.
    pass 

def weather_bot(user_input: str):
    # This simulates an AI deciding to call the 'get_weather' tool
    # Let's pretend the AI correctly identifies 'Los Angeles'
    return {
        "tool_calls": [
            {"name": "get_weather", "arguments": {"location": "Los Angeles"}}
        ],
        "final_output": "The weather in Los Angeles is 72°F and sunny."
    }