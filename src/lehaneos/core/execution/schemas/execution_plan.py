from pydantic import BaseModel, Field


class ExecutionPlan(BaseModel):
    """Represent a resolved execution plan for an infrastructure action.

    Combine an execution action with its target configuration,
    transport mechanism, runner, and script.

    This model describes the execution context without performing
    the operation itself.

    Attributes:
        action_name: Identifier of the execution action.
        target_identifier: Identifier of the configured execution target.
        target_name: Human-readable name of the execution target.
        host: Hostname or address of the target system.
        platform: Operating system of the target.
        transport: Transport mechanism used to reach the target.
        runner: Name of the component responsible for execution.
        script: Script identifier or path to execute.
    """
    action_name: str = Field(..., description="Execution action identifier")
    target_identifier: str = Field(..., description="Execution target identifier")
    target_name: str = Field(..., description="Execution target display name")
    host: str = Field(..., description="Target hostname or address")
    platform: str = Field(..., description="Target operating system")
    transport: str = Field(..., description="Execution transport mechanism")
    runner: str = Field(..., description="Execution runner name")
    script: str = Field(..., description="	Script identifier or path")