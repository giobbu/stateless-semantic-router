import hashlib
import uuid
from qdrant_client import AsyncQdrantClient, models
import os
import asyncio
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

## CHECK
    async def check_collection_exists(self, collection_name: str) -> bool:
        """
        Check if a collection exists in Qdrant.
        """
        try:
            return await self.client.collection_exists(collection_name)
        except Exception as e:
            raise RuntimeError(f"Failed to check if collection '{collection_name}' exists: {e}")
        
    async def check_collection_has_routes(self, collection_name: str) -> bool:
        """
        Check if a collection has any routes (points) in Qdrant.
        """
        try:
            collection_info = await self.client.get_collection(collection_name)
            return collection_info.points_count > 0
        except Exception as e:
            raise RuntimeError(f"Failed to check if collection '{collection_name}' has routes: {e}")

## CREATE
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

## ADD   
    async def add_vector_points(self,
                         collection_name: str, 
                         routes: list[dict], 
                         embeddings: list[list[float]]):
        """
        Add routes and their embeddings to the specified Qdrant collection.
        """
        try:
            list_index_points = []
            list_upsert_points = []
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
                list_upsert_points.append({"id": point_id,
                                           "name": route["name"]
                                            })
            await self.client.upsert(collection_name=collection_name, 
                                     points=list_index_points
                                    )
            return list_upsert_points
        except Exception as e:
            raise RuntimeError(f"Failed to add routes to collection '{collection_name}': {e}")

## GET      
    async def list_collections(self) -> list[str]:
        """
        List all collections in Qdrant.
        """
        try:
            response = await self.client.get_collections()
            names = [c.name for c in response.collections]
            infos = await asyncio.gather(*(self.client.get_collection(name) for name in names))
            return [
                {
                    "name": name,
                    "num_points": info.points_count
                }
                for name, info in zip(names, infos)
            ]
        except Exception as e:
            raise RuntimeError(f"Failed to list collections: {e}") from e
        
    async def list_routes(self, collection_name: str):
        """
        Get information about a specific collection in Qdrant.
        """
        try:
            return await self.client.get_collection(collection_name)
        except Exception as e:
            raise RuntimeError(f"Failed to get info for collection '{collection_name}': {e}")
        
    async def get_most_similar_vector(self, query_embedding: list[float], collection_name: str):
        """
        Retrieve the most similar route from the specified Qdrant collection based on the query embedding.
        """
        response = await self.client.query_points(
                                                collection_name=collection_name,
                                                query=query_embedding,
                                                limit=1,
                                                with_payload=True,
                                                )
        most_similar_route = response.points[0]
        return most_similar_route

## REMOVE
    async def remove_collection(self, collection_name: str):
        """
        Remove a collection from Qdrant.
        """
        try:
            await self.client.delete_collection(collection_name)
        except Exception as e:
            raise RuntimeError(f"Failed to remove collection '{collection_name}': {e}")
        
    async def remove_vector_points(self, collection_name: str, route_names: list[str]):
        """
        Remove specific routes from a Qdrant collection based on their names.
        """
        try:
            # Generate point IDs based on route names
            hexdigests = [hashlib.md5(name.encode()).hexdigest() for name in route_names]
            point_ids = [str(uuid.UUID(hexdigest)) for hexdigest in hexdigests]
            await self.client.delete_points(collection_name=collection_name, points=point_ids)
        except Exception as e:
            raise RuntimeError(f"Failed to remove routes from collection '{collection_name}': {e}")
        

