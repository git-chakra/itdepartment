from common.messaging import MessageQueue
from common.storage import Storage
import os
import uuid
import asyncio

class Planner:
    def __init__(self):
        self.queue = MessageQueue(os.getenv('REDIS_URL', 'redis://localhost:6379'))
        self.storage = Storage(os.getenv('MINIO_URL', 'localhost:9000'))
    
    async def create_plan(self, goal: str) -> dict:
        plan_id = str(uuid.uuid4())
        plan = {
            "id": plan_id,
            "goal": goal,
            "status": "in_progress",
            "tasks": [
                {
                    "id": str(uuid.uuid4()),
                    "agent": "requirements",
                    "task": goal,
                    "status": "pending"
                },
                {
                    "id": str(uuid.uuid4()),
                    "agent": "ux",
                    "task": "Create UX wireframes",
                    "status": "pending",
                    "depends_on": []  # Will be filled with requirements task ID
                }
            ]
        }
        
        # Store the plan
        plan_path = f"plans/{plan_id}.json"
        self.storage.store_artifact(str(plan).encode(), plan_path)
        
        # Enqueue first task
        self.queue.enqueue_task('requirements_queue', plan['tasks'][0])
        
        # Start background task to monitor progress
        asyncio.create_task(self._monitor_plan(plan_id))
        
        return plan
    
    async def _monitor_plan(self, plan_id: str):
        """Monitor plan progress by checking result queue"""
        while True:
            try:
                result = self.queue.dequeue_task('results_queue')
                if result:
                    print(f"Received result: {result}")
                    # Here we would update plan status and trigger next tasks
            except Exception as e:
                print(f"Error monitoring plan: {e}")
            await asyncio.sleep(1)