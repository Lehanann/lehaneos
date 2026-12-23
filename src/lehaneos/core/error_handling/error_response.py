
from pydantic import BaseModel, Field

from lehaneos.core.enums.error_category import ErrorCategory

class ErrorResponse(BaseModel):
    """Represent a standardized application error response.

    Provide structured error information independent of the
    interface responsible for presenting the error.

    Attributes:
        category: Classification of the error.
        code: Application-specific error identifier.
        message: Human-readable error description.
        exception_type: Name of the originating exception class.
    """
    category: ErrorCategory = Field(..., description="Application error category")
    code: str = Field(..., description="Application-specific error code")
    message: str = Field(..., description="Human-readable error message")
    exception_type: str = Field(..., description="Originating exception class name")
