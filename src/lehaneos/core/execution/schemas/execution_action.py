from pydantic import BaseModel, Field


class ExecutionAction(BaseModel):
    name: str = Field(..., description="Action Name")
    target: str = Field(..., description="Target of the action")
    runner: str = Field(..., description="Runner name of the action")
    script: str = Field(..., description="Script of the action")