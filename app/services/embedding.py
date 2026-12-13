import os
import numpy as np
import httpx
from dotenv import load_dotenv
from app.config import config

load_dotenv()  # Load environment variables from .env file

EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME")
DMR_URL = os.getenv("DMR_URL")

class EmbeddingService:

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
        return [np.asarray(item["embedding"], dtype=np.float32) for item in items]
    
    def cosine_similarity(a, b):
        """
        Compute the cosine similarity between two vectors.
        """
        denominator = np.linalg.norm(a) * np.linalg.norm(b)
        if denominator == 0:
            return 0.0
        return float(np.dot(a, b) / denominator)