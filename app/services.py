import os
import numpy as np
import httpx

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "ai/qwen3-embedding")
DMR_URL = os.getenv("DMR_URL", "http://localhost:12434/engines/v1")

async def embed(client: httpx.AsyncClient, texts: list[str]) -> list[np.ndarray]:
    """
    Generate embeddings using Docker Model Runner.
    """
    response = await client.post(f"{DMR_URL}/embeddings",
                                 json={
                                        "model": EMBEDDING_MODEL,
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
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    if denominator == 0:
        return 0.0
    return float(np.dot(a, b) / denominator)
