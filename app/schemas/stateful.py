from pydantic import BaseModel, Field
from app.schemas.route import Route

# Registry request and response models for registering routes in a Qdrant collection

class RegisteredRoute(BaseModel):
    """
    Represents a route that has been registered in a Qdrant collection.
    """
    id: str = Field(..., description="The unique identifier of the registered route in the Qdrant collection.")
    name: str = Field(..., description="The name of the registered route.")

class RegistryRequest(BaseModel):
    """
    Represents a request to register a list of routes in a Qdrant collection.
    """
    collection_name: str = Field(..., min_length=5, description="Qdrant's collection name", examples=["routes_collection"])
    routes: list[Route] = Field(..., description="A list of available routes to rank based on semantic relevance.", examples=[{"name": "Route A", "description": "A scenic route through the mountains."}])

class RegistryResponse(BaseModel):
    """
    Represents the response from the registry operation, including a message and the registered routes.
    """
    message: str = Field(..., description="A message indicating the status of the routing operation.")
    collection_name: str = Field(..., description="Qdrant's collection name")
    routes: list[RegisteredRoute] = Field(..., description="A list of available routes that were registered in the collection.")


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
    name: str = Field(..., description="The name of the route.")
    description: str = Field(..., description="A brief description of the route.")
    score: float = Field(..., description="The semantic relevance score of the route.")

class SemanticResponse(BaseModel):
    """
    Represents the response from the semantic router, including the original query and ranked routes.
    """
    message: str = Field(..., description="A message indicating the status of the routing operation.")
    query: str = Field(..., description="The original semantic query.")
    retrieved_route: RouteScore = Field(..., description="The most relevant route.")


# Get all collections

class ListCollectionsResponse(BaseModel):
    """
    """
    message:str = Field(..., description="")
    num_collections:int = Field(..., description="")
    collections:list[dict] = Field(..., description="")