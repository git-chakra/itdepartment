from fastapi import FastAPI
from pydantic import BaseModel
from services.planner.planner import Planner

app = FastAPI()
planner = Planner()

@app.post("/plan")
async def create_plan(goal: str):
    return await planner.create_plan(goal)