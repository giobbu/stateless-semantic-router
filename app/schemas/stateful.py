from pydantic import BaseModel, Field
from app.schemas.route import Route

# Registry request and response models for registering routes in a Qdrant collection

class RegistryRequest(BaseModel):
    """
    Represents a request to register a list of routes in a Qdrant collection.
    """
    collection_name: str = Field(..., min_length=5, description="Qdrant's collection name", example="routes_collection")
    routes: list[Route] = Field(..., description="A list of available routes to rank based on semantic relevance.", examples=[{"name": "Route A", "description": "A scenic route through the mountains."},
                                                                                                                             {"name": "Route B", "description": "A fast route through the city."}])

class RegistryResponse(BaseModel):
    """
    Represents the response from the registry operation, including a message and the registered routes.
    """
    message: str = Field(..., description="A message indicating the status of the routing operation.")
    collection_name: str = Field(..., description="Qdrant's collection name")
    routes: list[Route] = Field(..., description="A list of available routes that were registered in the collection.")

# Get most relevant route by its semantic similarity with the query

class SemanticRequest(BaseModel):
    """
    Represents a semantic routing request containing a query and a list of routes.
    """
    query: str = Field(..., description="The semantic query to process.")
    collection_name: str = Field(..., description="Qdrant's collection name" )

class RouteScore(BaseModel):
    """
    Represents a route along with its semantic relevance score.
    """
    route: Route = Field(..., description="The route being scored.")
    score: float = Field(..., description="The semantic relevance score of the route.")

class SemanticResponse(BaseModel):
    """
    Represents the response from the semantic router, including the original query and ranked routes.
    """
    message: str = Field(..., description="A message indicating the status of the routing operation.")
    query: str = Field(..., description="The original semantic query.")
    retrieved_route: RouteScore = Field(..., description="The most relevant route.")