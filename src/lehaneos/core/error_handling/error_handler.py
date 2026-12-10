from lehaneos.core.enums.error_category import ErrorCategory
from lehaneos.core.error_handling.error_response import ErrorResponse
from lehaneos.core.exceptions.base import LehaneosBusinessError, LehaneosTechnicalError


def error_handler(exc_value):

    if isinstance(exc_value, LehaneosBusinessError):
        return ErrorResponse(
            category=ErrorCategory.BUSINESS,
            code=exc_value.code,
            message=exc_value.message,
            exception_type=exc_value.__class__.__name__,
        )

    if isinstance(exc_value, LehaneosTechnicalError):
        return ErrorResponse(
            category=ErrorCategory.TECHNICAL,
            code=exc_value.code,
            message=exc_value.message,
            exception_type=exc_value.__class__.__name__,
        )

    return ErrorResponse(
        category=ErrorCategory.UNKNOWN,
        code="UNHANDLED_EXCEPTION",
        message="An unexpected error occurred.",
        exception_type=exc_value.__class__.__name__,
    )