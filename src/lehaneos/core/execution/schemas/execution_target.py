from pydantic import BaseModel, Field


class ExecutionTarget(BaseModel):
    """
    Represent a server target.
    """
    identifier: str = Field(..., description="Target identifier")
    name: str = Field(..., description="Target name")
    host: str = Field(..., description="Target host")
    platform: str = Field(..., description="Target operating system")
    transport: str = Field(..., description="Target transport mode")
    description: str = Field(..., description="Target description")