from fastapi import status, HTTPException, APIRouter, Depends
from loguru import logger
from app.schemas.stateless import SemanticRequest as StatelessRequest
from app.schemas.stateless import SemanticResponse as StatelessResponse
from app.services.stateless import StatelessRoutingService
from app.dependencies.services import get_embedding_service

router = APIRouter()

@router.post("/router",
            status_code=status.HTTP_200_OK,
            response_model=StatelessResponse,
            summary="Stateless Semantic Router",
            description="Ranks available routes by semantic relevance.")
async def stateless_semantic_router(body: StatelessRequest, embedding_service = Depends(get_embedding_service)):
    """
    Endpoint to rank available routes based on semantic relevance to a given query.
    """
    try:
        stateless_routing_service = StatelessRoutingService(embedding_service=embedding_service)
        results = await stateless_routing_service.rank_routes(query=body.query, 
                                                              routes=[route.model_dump() for route in body.routes]) 
        response = {
                    "message": "Routes ranked successfully",
                    "query": body.query,
                    "routes": results
                    }
        return response

    except HTTPException:
        raise
    except Exception:
        logger.exception("Semantic routing failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Semantic routing failed"
        )