from fastapi import Request 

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