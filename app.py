from fastapi import FastAPI
from agent import Agent35
app = FastAPI(title="Elearning-Progress-Synchronizer")
agent = Agent35()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
