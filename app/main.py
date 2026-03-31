from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.agent import run_agent

app = FastAPI()

class Query(BaseModel):
    query: str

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

@app.post("/ask")
def ask(q: Query):
    try:
        return run_agent(q.query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    