from app.mcp_client import get_weather

def run_agent(query: str):
    if "weather" not in query.lower():
        return {"response": "Only weather queries supported for now."}

    # naive extraction (good enough for MVP)
    words = query.split()
    city = words[-1]

    data = get_weather(city)

    return {
        "response": f"Weather in {city}: {data['temp']}°C, {data['condition']}"
    }