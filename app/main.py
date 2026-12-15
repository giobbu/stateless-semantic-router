from fastapi import FastAPI, status
from loguru import logger
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from app.router import router as stateless_semantic_router

load_dotenv()  # Load environment variables from .env file

def get_embedding_service(app: FastAPI):
    """
    Retrieve the EmbeddingService instance from the FastAPI application state.
    """
    return app.state.embedding_service

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Initialize the HTTP client for the application
    logger.info("Starting semantic router")

    # Initialize the EmbeddingService for the application
    from app.services.embedding import EmbeddingService
    embedding_service = EmbeddingService()
    await embedding_service.init_client()
    app.state.embedding_service = embedding_service
    logger.info("Embedding service initialized")

    # Initialize the Qdrant client for the application
    from app.services.index import IndexService
    index_service = IndexService()
    await index_service.init_client()
    app.state.index_service = index_service
    logger.info("Qdrant client initialized")

    yield

    # Close the clients when the application is shutting down
    await embedding_service.close_client()
    logger.info("Embedding service closed")
    await index_service.close_client()
    logger.info("Qdrant client closed")

    logger.info("Stopping semantic router")

app = FastAPI(lifespan=lifespan)

@app.get("/", status_code=status.HTTP_200_OK)
async def health_check():
    """
    Health check endpoint to verify that the semantic router is running.
    """
    return {"status": "semantic router is running"}

app.include_router(stateless_semantic_router, 
                   prefix="/api", 
                   tags=["Semantic Router"])
