from pydantic import BaseModel, Field

class Route(BaseModel):
    name: str = Field(..., description="The name of the route.")
    description: str = Field(..., description="A brief description of the route.")


class SemanticRequest(BaseModel):
    query: str = Field(..., description="The semantic query to process.")
    routes: list[Route] = Field(..., min_length=1)


class RouteScore(BaseModel):
    route: Route
    score: float


class SemanticResponse(BaseModel):
    message: str
    query: str = Field(..., description="The original semantic query.")
    routes: list[RouteScore]