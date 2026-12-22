import os
import numpy as np
import httpx
from dotenv import load_dotenv
from app.config import config
from app.schemas.stateless import RouteScore

load_dotenv()  # Load environment variables from .env file

EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME")
EMBEDDING_MODEL_CTX = int(os.getenv("EMBEDDING_MODEL_CTX"))
DMR_URL = os.getenv("DMR_URL")

class EmbeddingService:
    """
    Embedding Service that interacts with Docker Model Runner to generate embeddings for text.
    """

    def __init__(self):
        self.embedding_url = DMR_URL

    async def init_client(self):
        """
        Initialize the HTTP client for embedding service.
        """
        self.client = httpx.AsyncClient(base_url=self.embedding_url, 
                                        timeout=config.CLIENT_TIMEOUT)
        
    async def close_client(self):
        """
        Close the HTTP client for embedding service.
        """
        await self.client.aclose()

    def get_embedding_model_name(self) -> str:
        """
        Get the name of the embedding model.
        """
        return EMBEDDING_MODEL_NAME

    def get_embedding_model_ctx(self) -> int:
        """
        Get the context size of the embedding model.
        """
        return EMBEDDING_MODEL_CTX

    async def embed(self, texts: list[str]) -> list[np.ndarray]:
        """
        Generate embeddings using Docker Model Runner.
        """
        response = await self.client.post("/embeddings", 
                                          json={"model": EMBEDDING_MODEL_NAME, 
                                                "input": texts})
        # Raise an exception if the request was unsuccessful
        response.raise_for_status()
        # Parse the JSON response
        data = response.json()
        # Preserve embedding order using the API index
        items = sorted(data["data"], key=lambda item: item["index"])
        embeddings = [np.asarray(item["embedding"], dtype=np.float32) for item in items]
        return embeddings
    
    def cosine_similarity(self, vec_a, vec_b):
        """
        Compute the cosine similarity between two vectors.
        """
        denominator = np.linalg.norm(vec_a) * np.linalg.norm(vec_b)   # norms: ||a|| * ||b||
        if denominator == 0:
            return 0.0
        return float(np.dot(vec_a, vec_b) / denominator)  # cosine similarity: (a . b) / (||a|| * ||b||)
    
    def get_sorted_vectors_by_similarity(self, query_embedding, route_embeddings, routes):
        """
        Sort routes based on their cosine similarity to the query embedding.
        """
        results = [RouteScore(route=route, score=self.cosine_similarity(vec_a=query_embedding, vec_b=embedding))
                   for route, embedding in zip(routes, route_embeddings)]
        return sorted(results, key=lambda x: x.score, reverse=True)