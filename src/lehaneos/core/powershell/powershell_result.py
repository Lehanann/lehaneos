from typing import Any

from pydantic import BaseModel, Field

from lehaneos.core.powershell.powershell_status import PowerShellStatus


class PowerShellResult(BaseModel):
    """Represent a standardized result returned by a PowerShell script.

    Provide a consistent response structure for PowerShell operations,
    including execution status, result code, message, and optional
    operation-specific data.

    Attributes:
        code: Application-specific result code returned by the script.
        status: Execution status of the PowerShell operation.
        message: Human-readable description of the execution result.
        data: Dictionary containing operation-specific result data.
    """
    code: str = Field(..., description="PowerShell operation result code")
    status: PowerShellStatus = Field(..., description="PowerShell execution status")
    message: str = Field(..., description="	PowerShell execution result message")
    data: dict[str, Any] = Field(..., description="	Operation-specific result data")
