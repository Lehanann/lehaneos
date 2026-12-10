from lehaneos.core.exceptions.base import LehaneosTechnicalError

class PowerShellError(LehaneosTechnicalError):
    pass

class PowerShellInvalidResponseError(PowerShellError):
    def __init__(self,):
        super().__init__(
            message='Unable to process the PowerShell response.',
            code="POWERSHELL_INVALID_RESPONSE"
        )

class PowerShellExecutionError(PowerShellError):
    def __init__(self,):
        super().__init__(
            message=f'PowerShell execution failed.',
            code="POWERSHELL_EXECUTION_FAILED"
        )

class PowerShellUnexpectedError(PowerShellError):
    def __init__(self,):
        super().__init__(
            message="An unexpected PowerShell error occurred.",
            code="POWERSHELL_UNEXPECTED_ERROR"
        )