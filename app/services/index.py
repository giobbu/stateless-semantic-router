import hashlib
import uuid
from qdrant_client import AsyncQdrantClient, models
from app.config import config

class IndexService:

    def __init__(self):
        self.client_url = f"http://{config.QDRANT_HOST}:{config.QDRANT_PORT}"

    async def init_client(self):
        """
        Initialize the Qdrant client.
        """
        self.client = AsyncQdrantClient(url=self.client_url)

    async def close_client(self):
        """
        Close the Qdrant client.
        """
        await self.client.close()

    async def create_new_collection(self, collection_name: str, vector_size: int):
        """
        Create a collection in Qdrant if it doesn't exist.
        """
        try:
            if not await self.client.collection_exists(collection_name):
                await self.client.create_collection(
                    collection_name=collection_name,
                    vectors_config=models.VectorParams(size=vector_size, distance=models.Distance.COSINE)
                )
        except Exception as e:
            raise RuntimeError(f"Failed to create collection '{collection_name}': {e}")
        
    async def add_routes_to_collection(self, 
                                       collection_name: str, 
                                       routes: list[dict], 
                                       embeddings: list[list[float]]):
        """
        Add routes and their embeddings to the specified Qdrant collection.
        """
        try:
            list_index_points = []
            for route, embedding in zip(routes, embeddings):
                hexdigest = hashlib.md5(f"{route['name']}".encode()).hexdigest()
                point_id = str(uuid.UUID(hexdigest))
                index_point = models.PointStruct(id=point_id,
                                                vector=embedding,
                                                payload={"name": route["name"],
                                                         "description": route["description"]
                                                        }
                                                        )
                list_index_points.append(index_point)
            await self.client.upsert(collection_name=collection_name, 
                                     points=list_index_points
                                    )
        except Exception as e:
            raise RuntimeError(f"Failed to add routes to collection '{collection_name}': {e}")