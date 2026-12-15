from fastapi import FastAPI

def get_embedding_service(app: FastAPI):
    """
    Retrieve the EmbeddingService instance from the FastAPI application state.
    """
    return app.state.embedding_service