from pydantic import BaseModel, Field
from app.schemas.route import Route


class SemanticRequest(BaseModel):
    """
    Represents a semantic routing request containing a query and a list of routes.
    """
    query: str = Field(..., min_length=5, description="The semantic query to process.", example="Find the best route for a scenic drive.")
    routes: list[Route] = Field(..., description="A list of available routes to rank based on semantic relevance.", example=[{"name": "Route A", "description": "A scenic route through the mountains."}, 
                                                                                                                             {"name": "Route B", "description": "A fast route through the city."}])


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
    routes: list[RouteScore] = Field(..., description="A list of routes ranked by their semantic relevance to the query.")