from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "AI Agent is running"}

@app.get("/weather")
def weather(city: str):
    return {
        "city": city,
        "temp": 28,
        "condition": "Sunny"
    }