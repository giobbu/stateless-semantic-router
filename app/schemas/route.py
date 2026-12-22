from pydantic import BaseModel, Field

class Route(BaseModel):
    """
    Represents a route with a name and description.
    """
    name: str = Field(..., min_length=5, description="The name of the route.")
    description: str = Field(..., min_length=5, description="A brief description of the route.")

