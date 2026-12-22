from app.schemas.stateless import RouteScore
from loguru import logger
from app.services.embedding import EmbeddingService

class StatelessRoutingService:
    """
    Stateless Routing Service that ranks available routes based on semantic relevance to a given query.
    """
    def __init__(self, embedding_service: EmbeddingService):
        self.embedding_service = embedding_service

    async def rank_routes(self, query: str, routes: list[dict]) -> list[RouteScore]:
        """
        Rank the provided routes based on their semantic relevance to the query.
        """
        # embedding strategy: concatenate route name and description for embedding
        route_texts = [f"{route['name']}: {route['description']}" for route in routes]
        # make a single call to the embedding service for both the query and the routes
        embeddings = await self.embedding_service.embed(texts=[query] + route_texts)
        query_embedding, route_embeddings = embeddings[0], embeddings[1:]  # separate query embedding from route embeddings
        # rank routes by similarity to the query embedding
        results = self.embedding_service.get_sorted_vectors_by_similarity(query_embedding=query_embedding, 
                                                                          route_embeddings=route_embeddings, 
                                                                          routes=routes)
        return results