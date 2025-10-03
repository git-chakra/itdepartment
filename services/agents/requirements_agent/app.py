from fastapi import FastAPI
import asyncio
from services.agents.base_agent import BaseAgent
import openai

app = FastAPI()
agent = None

class RequirementsAgent(BaseAgent):
    async def process_task(self, task: dict) -> dict:
        prompt = f"""Analyze the following project goal and create a requirements specification:
        Goal: {task['task']}
        
        Provide requirements in JSON format with:
        - Functional requirements
        - Technical requirements
        - User stories
        """
        
        # Mock response for now - replace with actual OpenAI call later
        requirements = {
            "functional_requirements": [
                "User authentication",
                "Data storage",
                "API endpoints"
            ],
            "technical_requirements": [
                "FastAPI backend",
                "PostgreSQL database",
                "JWT authentication"
            ],
            "user_stories": [
                "As a user, I can sign up and login",
                "As a user, I can store and retrieve data"
            ]
        }
        
        # Store the requirements as an artifact
        artifact_path = f"requirements/{task['id']}.json"
        self.storage.store_artifact(str(requirements).encode(), artifact_path)
        
        return {
            "status": "completed",
            "artifact_path": artifact_path,
            "requirements": requirements
        }

@app.on_event("startup")
async def startup_event():
    global agent
    agent = RequirementsAgent()
    asyncio.create_task(process_tasks())

async def process_tasks():
    while True:
        try:
            task = agent.queue.dequeue_task('requirements_queue')
            if task:
                result = await agent.process_task(task)
                agent.queue.enqueue_task('results_queue', result)
        except Exception as e:
            print(f"Error processing task: {e}")
        await asyncio.sleep(1)