from fastapi import FastAPI, status, HTTPException, Request
from loguru import logger
from contextlib import asynccontextmanager
from app.schemas.router import SemanticRequest, SemanticResponse, RouteScore
from app.services.embedding import embed, cosine_similarity
from app.config import config
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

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

@app.post(
    "/router",
    status_code=status.HTTP_200_OK,
    response_model=SemanticResponse,
    summary="Semantic Router",
    description="Ranks available routes by semantic relevance."
)
async def semantic_router(request:Request, body: SemanticRequest):

    # embedding strategy: concatenate route name and description for embedding
    route_texts = [f"{route.name}: {route.description}" for route in body.routes]

    try:
        # make a single call to the embedding service for both the query and the routes
        TODO refactoring -- app.state.embedding_service.embed(texts=[body.query] + route_texts)
        embeddings = await embed(aclient=request.app.state.aclient, 
                                 texts=[body.query] + route_texts)
        
        query_embedding, route_embeddings = embeddings[0], embeddings[1:]  # first embedding is for the query, rest are for the routes
        results = [RouteScore(route=route, score=cosine_similarity(query_embedding, embedding)
                              ) for route, embedding in zip(body.routes, route_embeddings)
                            ]
        # Sort the results by score in descending order
        results.sort(key=lambda item: item.score, reverse=True)

        return SemanticResponse(message="Semantic routing completed successfully.",
                                query=body.query,
                                routes=results
                            )

    except HTTPException:
        raise
    except Exception:
        logger.exception("Semantic routing failed")
        raise HTTPException(
            status_code=500,
            detail="Semantic routing failed"
        )

