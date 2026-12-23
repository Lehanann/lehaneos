from pydantic import BaseModel, Field


class ExecutionAction(BaseModel):
    """Represent an execution action defined in infrastructure reference data.

    Describe the target, execution runner, and script associated
    with an action available to the LehanEOS execution engine.

    Attributes:
        name: Unique identifier of the execution action.
        target: Identifier of the execution target.
        runner: Name of the runner responsible for executing the action.
        script: Script identifier or path associated with the action.
    """
    name: str = Field(..., description="Execution action identifier")
    target: str = Field(..., description="Execution target identifier")
    runner: str = Field(..., description="Execution runner name")
    script: str = Field(..., description="Script identifier or path")