class LehaneosError(Exception):
    """Base exception for application-level errors in LehanEOS.

    Provide a standardized error message and application-specific
    error code for business and technical exceptions.
    """
    def __init__(self, message: str, code: str)->None:
        """Initialize the application exception.

        Args:
            message: Human-readable description of the error.
            code: Application-specific identifier of the error.
        """
        super().__init__(message)
        self.message = message
        self.code = code

class LehaneosBusinessError(LehaneosError):
    """Base exception for business rule violations in LehanEOS."""
    pass

class LehaneosTechnicalError(LehaneosError):
    """Base exception for technical and infrastructure failures.

    Represent failures involving external systems, network connections,
    databases, SSH, PowerShell, or other infrastructure components.
    """
    pass
