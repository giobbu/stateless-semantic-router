from loguru import logger
from fastapi import APIRouter, status, Depends, HTTPException
from app.schemas.stateful import RegistryRequest, RegistryResponse, ListCollectionsResponse
from app.schemas.stateful import SemanticRequest as StatefulRequest
from app.schemas.stateful import SemanticResponse as StatefulResponse
from app.services.stateful import StatefulRouterService
from app.dependencies.services import get_stateful_service

router = APIRouter()

@router.post("/register",
            status_code=status.HTTP_200_OK,
            response_model=RegistryResponse,
            summary="Registry New Routes",
            description="Ranks available routes by semantic relevance.")
async def route_register(body: RegistryRequest,
                         router_service:StatefulRouterService=Depends(get_stateful_service)):
    """
    Registers new routes in a Qdrant collection. If the collection does not exist, it will be created automatically.
    """
    logger.info(f"Received request to register routes in collection '{body.collection_name}'.")
 
    # check collection exists
    collection_exists = await router_service.check_collection_exists(collection_name=body.collection_name)
    if not collection_exists:
        await router_service.register_new_collection(collection_name=body.collection_name) 
    logger.info(f"Registering routes in collection '{body.collection_name}'.")

    # add routes
    list_embedded_routes = await router_service.add_routes(routes=[route.model_dump() for route in body.routes],
                                    collection_name=body.collection_name)
    logger.info(f"Routes registered successfully in collection '{body.collection_name}'.")

    return RegistryResponse(message="Routes registered successfully.",
                            collection_name=body.collection_name,
                            routes=list_embedded_routes)
        
@router.post("/routing",
             status_code=status.HTTP_200_OK,
             response_model=StatefulResponse,
             summary="Query Routes by Semantic Similarity",
             description="Retrieves the most relevant route based on semantic similarity to the provided query.")
async def query_routing(body: StatefulRequest,
                        router_service:StatefulRouterService=Depends(get_stateful_service)):
    """
    Retrieves the most relevant route from a specified collection based on semantic similarity to the provided query.
    """
    # check if collection exists
    collection_exists = await router_service.check_collection_exists(collection_name=body.collection_name)
    if not collection_exists:
        logger.error(f"Collection '{body.collection_name}' does not exist.")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Collection '{body.collection_name}' does not exist.")
    # check if collection has any routes
    collection_has_routes = await router_service.check_collection_has_routes(collection_name=body.collection_name)
    if not collection_has_routes:
        logger.error(f"Collection '{body.collection_name}' has no registered routes.")
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Collection '{body.collection_name}' has no registered routes.")
    
    # get the most relevant route based on semantic similarity
    relevant_route = await router_service.get_relevant_route(query=body.query, collection_name=body.collection_name)
    logger.info(f"Retrieved most relevant route for query '{body.query}' in collection '{body.collection_name}'.")
    return StatefulResponse(message="Most relevant route retrieved successfully.",
                            query=body.query,
                            retrieved_route=relevant_route)

@router.get("/collections",
            status_code=status.HTTP_200_OK,
            response_model=ListCollectionsResponse,
            summary="List All Collections",
            description="Retrieves a list of all collections in Qdrant.")
async def list_collections(router_service:StatefulRouterService=Depends(get_stateful_service)):
    """
    Retrieves a list of all collections in Qdrant.
    """
    collections = await router_service.get_collections()
    logger.info(f"Retrieved {len(collections)} collections from Qdrant.")
    num_collections = len(collections)
    return ListCollectionsResponse(message="Collections retrieved succesfully",
                                   num_collections=num_collections,
                                   collections=collections
                                   )
