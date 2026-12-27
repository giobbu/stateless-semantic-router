from fastapi import Request, Depends
from app.services.embedding import EmbeddingService
from app.services.index import IndexService
from app.services.stateful import StatefulRouterService

def get_embedding_service(request: Request):
    """
    Retrieve the EmbeddingService instance from the FastAPI application state.
    """
    return request.app.state.embedding_service

def get_index_service(request: Request):
    """
    Retrieve the IndexService instance from the FastAPI application state.
    """
    return request.app.state.index_service

def get_stateful_service(embedding_service:EmbeddingService=Depends(get_embedding_service),
                         index_service:IndexService=Depends(get_index_service)):
    """
    get stateful router service from embedding and index dependencies
    """
    router_service = StatefulRouterService(embedding_service=embedding_service,
                                           index_service=index_service
                                           )
    return router_service