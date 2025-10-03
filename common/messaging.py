import redis
import json

class MessageQueue:
    def __init__(self, url: str):
        self.redis = redis.from_url(url)
    
    def enqueue_task(self, queue: str, task: dict):
        self.redis.lpush(queue, json.dumps(task))
    
    def dequeue_task(self, queue: str) -> dict:
        task = self.redis.brpop(queue)
        return json.loads(task[1])