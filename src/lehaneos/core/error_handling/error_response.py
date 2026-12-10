
from pydantic import BaseModel, Field

from lehaneos.core.enums.error_category import ErrorCategory

class ErrorResponse(BaseModel):
    category: ErrorCategory = Field(..., description="Error category")
    code: str = Field(..., description="Error code")
    message: str = Field(..., description="Error message")
    exception_type: str = Field(..., description="Error type")
