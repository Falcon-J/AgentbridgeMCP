import os
import requests

# In deployment, use the same service (localhost:8080). In local dev, use separate server on 8001
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8080/weather")

def get_weather(city: str):
    if not city:
        raise ValueError("city required")

    res = requests.get(f"{MCP_SERVER_URL}?city={city}")

    if res.status_code != 200:
        raise Exception("MCP request failed")

    return res.json()