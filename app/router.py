from fastapi import APIRouter
from app.endpoints.stateless import router as stateless_semantic_router
from app.endpoints.stateful import router as stateful_semantic_router

router = APIRouter()

router.include_router(stateless_semantic_router, tags=["Stateless Semantic Router (Demo)"])
router.include_router(stateful_semantic_router, tags=["Stateful Semantic Router"])

