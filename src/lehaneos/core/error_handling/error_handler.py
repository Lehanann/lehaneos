from lehaneos.core.enums.error_category import ErrorCategory
from lehaneos.core.error_handling.error_response import ErrorResponse
from lehaneos.core.exceptions.base import LehaneosBusinessError, LehaneosTechnicalError


def error_handler(exc_value: Exception) -> ErrorResponse:
    """Convert an exception into a standardized application error response.

    Classify known LehanEOS exceptions as business or technical errors
    and preserve their application error codes and messages.

    Convert unrecognized exceptions into generic error responses
    without exposing their original messages.

    Args:
        exc_value: Exception to classify and normalize.

    Returns:
        ErrorResponse: Standardized error information containing
            the category, application code, message, and exception type.
    """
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