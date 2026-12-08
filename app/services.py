import os
import numpy as np
import httpx
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME")

async def embed(aclient: httpx.AsyncClient, texts: list[str]) -> list[np.ndarray]:
    """
    Generate embeddings using Docker Model Runner.
    """
    response = await aclient.post("/embeddings",
                                 json={
                                        "model": EMBEDDING_MODEL_NAME,
                                        "input": texts
                                    }
                                )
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
