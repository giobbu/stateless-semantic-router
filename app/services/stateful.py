from app.services.embedding import EmbeddingService
from app.services.index import IndexService
from loguru import logger

class StatefulRouterService:
    """
    RegistryService is responsible to register service for routing. 
    Each service is embedded and then indexed for semantic search.
    """

    def __init__(self, embedding_service: EmbeddingService, index_service: IndexService):
        """
        Initialize the RegistryService with the provided service instances.
        """
        self.embedding_service = embedding_service
        self.index_service = index_service

## REGISTER

    async def register_new_collection(self, collection_name: str):
        """
        Register a new collection in Qdrant if it does not already exist.
        """
        logger.info(f"Collection '{collection_name}' does not exist. Creating new collection.")
        embedding_context_window = self.embedding_service.get_embedding_model_ctx()
        await self.index_service.create_new_collection(collection_name=collection_name,
                                                  vector_size=embedding_context_window)
        logger.info(f"Collection '{collection_name}' created successfully.")

## CHECK

    async def check_collection_exists(self, collection_name: str) -> bool:
        """
        Check if a collection exists in Qdrant.
        """
        return await self.index_service.check_collection_exists(collection_name=collection_name)
    
    async def check_collection_has_routes(self, collection_name: str) -> bool:
        """
        Check if a collection has any routes (points) in Qdrant.
        """
        return await self.index_service.check_collection_has_routes(collection_name=collection_name)

## ADD
    async def add_routes(self, collection_name: str, routes: list[dict]):
        """
        Register a single service by embedding its routes and indexing them in Qdrant.
        """
        # Embed service routes using the embedding service.
        routes_to_embed = [f"{route['name']}: {route['description']}" for route in routes]
        embeddings = await self.embedding_service.embed(texts=routes_to_embed)
        logger.info(f"Embedded {len(routes)} routes for collection '{collection_name}'.")
        # Index embedded routes in Qdrant using the index service.
        list_embedded_routes = await self.index_service.add_vector_points(collection_name=collection_name, 
                                                                            routes=routes, 
                                                                            embeddings=embeddings
                                                                            )
        logger.info(f"Indexed {len(routes)} routes in collection '{collection_name}'.")
        return list_embedded_routes

## GET
    async def get_collections(self) -> list[dict]:
        """
        Retrieve all collections from Qdrant.
        """
        collections = await self.index_service.list_collections()
        logger.info(f"Retrieved {len(collections)} collections from Qdrant.")
        return collections
    
    async def get_routes(self, collection_name:str):
        pass
    
    async def get_relevant_route(self, query: str, collection_name:str) -> list[dict]:
        """
        Rank the provided routes based on their semantic relevance to the query.
        """
        # Embed the query using the embedding service.
        query_embedding = (await self.embedding_service.embed(texts=[query]))[0]
        logger.info(f"Embedded query for ranking routes.")
        
        # Retrieve the most relevant route from the index service.
        most_similar_route = await self.index_service.get_most_similar_vector(query_embedding=query_embedding, collection_name=collection_name)
        logger.info(f"Retrieved most similar route based on query.")
        
        relevant_route = {
                            "name": most_similar_route.payload["name"],
                            "description": most_similar_route.payload["description"],
                            "score": most_similar_route.score
                        }
        return relevant_route

## REMOVE

    async def remove_collection(self, collection_name:str):
        """
        Remove a collection from Qdrant.
        """
        await self.index_service.remove_collection(collection_name=collection_name)
        logger.info(f"Removed collection '{collection_name}' from Qdrant.")

    async def remove_routes(self, collection_name:str, routes:list[dict]):
        """
        Remove specific routes from a collection in Qdrant.
        """
        route_names = [route["name"] for route in routes]
        await self.index_service.remove_vector_points(collection_name=collection_name, 
                                                        route_names=route_names)
        logger.info(f"Removed {len(routes)} routes from collection '{collection_name}'.")



        

