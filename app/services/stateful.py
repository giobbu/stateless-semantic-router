from app.services.embedding import EmbeddingService
from app.services.index import IndexService
from loguru import logger

class StatefulRouterService:
    """
    RegistryService is responsible to register service for routing. Eache service is embedded and then indexed for semantic search.
    """

    def __init__(self, embedding_service: EmbeddingService, index_service: IndexService):
        """
        Initialize the RegistryService with the provided service instances.
        """
        self.embedding_service = embedding_service
        self.index_service = index_service

    def add_routes(self, routes: list[dict], collection_name: str):
        """
        Register a single service by embedding its routes and indexing them in Qdrant.
        """
        # Embed service routes using the embedding service.
        routes_to_embed = [f"{route['name']}: {route['description']}" for route in routes]
        embeddings = self.embedding_service.embed(texts=routes_to_embed)
        logger.info(f"Embedded {len(routes)} routes for collection '{collection_name}'.")
        # Index embedded routes in Qdrant using the index service.
        self.index_service.add_routes(collection_name=collection_name, 
                                      routes=routes, 
                                      embeddings=embeddings)
        logger.info(f"Indexed {len(routes)} routes in collection '{collection_name}'.")

    def get_route(self, query: str) -> list[dict]:
        """
        Rank the provided routes based on their semantic relevance to the query.
        """
        # Embed the query using the embedding service.
        query_embedding = self.embedding_service.embed(texts=[query])[0]
        logger.info(f"Embedded query for ranking routes.")
        # Retrieve the most relevant route from the index service.
        most_similar_route = self.index_service.get_most_similar_route(query_embedding=query_embedding)
        logger.info(f"Retrieved most similar route based on query.")
        return most_similar_route
        

