from lehaneos.core.exceptions.base import LehaneosTechnicalError

class PowerShellError(LehaneosTechnicalError):
    """Base exception for PowerShell-related technical failures."""
    pass

class PowerShellInvalidResponseError(PowerShellError):
    """Raised when a PowerShell response cannot be processed."""
    def __init__(self,) -> None:
        """Initialize the invalid PowerShell response exception."""
        super().__init__(
            message="Unable to process the PowerShell response.",
            code="POWERSHELL_INVALID_RESPONSE"
        )

class PowerShellExecutionError(PowerShellError):
    """Raised when a PowerShell command or script execution fails."""
    def __init__(self,) -> None:
        """Initialize the PowerShell execution failure exception."""
        super().__init__(
            message="PowerShell execution failed.",
            code="POWERSHELL_EXECUTION_FAILED"
        )

class PowerShellUnexpectedError(PowerShellError):
    """Raised when an unexpected PowerShell-related failure occurs."""
    def __init__(self,) -> None:
        """Initialize the unexpected PowerShell exception."""
        super().__init__(
            message="An unexpected PowerShell error occurred.",
            code="POWERSHELL_UNEXPECTED_ERROR"
        )