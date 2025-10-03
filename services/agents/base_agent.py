from common.messaging import MessageQueue
from common.storage import Storage
import os

class BaseAgent:
    def __init__(self):
        self.queue = MessageQueue(os.getenv('REDIS_URL'))
        self.storage = Storage(os.getenv('MINIO_URL'))
        
    async def process_task(self, task: dict) -> dict:
        raise NotImplementedError