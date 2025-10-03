from minio import Minio

class Storage:
    def __init__(self, url: str):
        self.client = Minio(
            url,
            access_key='minioadmin',
            secret_key='minioadmin',
            secure=False
        )
    
    def store_artifact(self, data: bytes, path: str) -> str:
        self.client.put_object('artifacts', path, data, len(data))
        return f'artifacts/{path}'