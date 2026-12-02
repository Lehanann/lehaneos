from pydantic import BaseModel, Field


class ExecutionPlan(BaseModel):
    """
    Represent a server target.
    """
    action_name: str = Field(..., description="Action Name")

    target_identifier: str = Field(..., description="Target identifier")
    target_name: str = Field(..., description="Target name")

    host: str = Field(..., description="Target host")
    platform: str = Field(..., description="Target operating system")
    transport: str = Field(..., description="Target transport mode")

    runner: str = Field(..., description="Runner name of the action")
    script: str = Field(..., description="Script of the action")