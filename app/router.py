from fastapi import APIRouter
from app.endpoints.stateless import router as stateless_semantic_router

router = APIRouter()

router.include_router(stateless_semantic_router, 
                      tags=["Stateless Semantic Router"])

