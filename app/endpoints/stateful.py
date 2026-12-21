from fastapi import APIRouter, status
from loguru import logger

router = APIRouter()

# ENPOINT REGISTER ROUTES (ONE/MANY) in Qdrant Collection

# request: body.list_dict_routes_name_description, body.collection_name
# response: message, collection_name, list_dict_routes_name_description

# fastapi dependecies:
# embedding service
# index service

# steps
# pydantic model for request body
# check collection exist
# call embedding service to get embeddings for each route
# call index service to insert embeddings into collection

@router.post("/register",
    status_code=status.HTTP_200_OK,
    response_model=StatefulResponse,
    summary="Registry New Routes",
    description="Ranks available routes by semantic relevance.")
async def route_register():
    pass






# ENDPOINT QUERY ROUTES and GET MOST SIMILAR ROUTE

# request: body.query_text, body.collection_name
# response: message, collection_name, route_name, route_description, similarity_score

# fastapi dependecies:
# embedding service
# index service

# steps
# pydantic model for request body
# check collection exist
# call embedding service to get embedding for query_text
# call index service to query collection for most similar route

@router.post("/routing")
async def query_routing():
    pass
