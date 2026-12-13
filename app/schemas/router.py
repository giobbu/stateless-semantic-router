from pydantic import BaseModel, Field

class Route(BaseModel):
    """
    Represents a route with a name and description.
    """
    name: str = Field(..., description="The name of the route.")
    description: str = Field(..., description="A brief description of the route.")


class SemanticRequest(BaseModel):
    """
    Represents a semantic routing request containing a query and a list of routes.
    """
    query: str = Field(..., description="The semantic query to process.")
    routes: list[Route] = Field(..., min_length=1, description="A list of available routes to rank based on semantic relevance.")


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