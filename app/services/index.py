import hashlib
import uuid
from qdrant_client import AsyncQdrantClient, models
import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

QDRANT_PORT = int(os.getenv("QDRANT_PORT"))
QDRANT_HOST = os.getenv("QDRANT_HOST")

class IndexService:

    def __init__(self):
        self.client_url = f"http://{QDRANT_HOST}:{QDRANT_PORT}"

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

    async def check_collection_exists(self, collection_name: str) -> bool:
        """
        Check if a collection exists in Qdrant.
        """
        try:
            return await self.client.collection_exists(collection_name)
        except Exception as e:
            raise RuntimeError(f"Failed to check if collection '{collection_name}' exists: {e}")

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
        
    async def add_routes(self,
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
        
    async def get_most_similar_route(self, query_embedding: list[float], collection_name: str):
        """
        Retrieve the most similar route from the specified Qdrant collection based on the query embedding.
        """
        response = await self.client.query_points(
                                                collection_name=collection_name,
                                                query=query_embedding,
                                                limit=1,
                                                with_payload=True,
                                            )
        return response
