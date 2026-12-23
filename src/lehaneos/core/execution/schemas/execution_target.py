from pydantic import BaseModel, Field


class ExecutionTarget(BaseModel):
    """Represent an infrastructure target available to the execution engine.

    Define the target identity, network location, operating system,
    and transport mechanism used to execute remote operations.

    Attributes:
        identifier: Unique identifier of the configured execution target.
        name: Human-readable name of the target.
        host: Hostname or network address of the target.
        platform: Operating system or platform of the target.
        transport: Communication mechanism used to reach the target.
        description: Human-readable description of the target.
    """
    identifier: str = Field(..., description="Execution target identifier")
    name: str = Field(..., description="Execution target display name")
    host: str = Field(..., description="Target hostname or network address")
    platform: str = Field(..., description="Target operating system or platform")
    transport: str = Field(..., description="Target communication transport")
    description: str = Field(..., description="Execution target description")