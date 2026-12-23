from enum import StrEnum

class ErrorCategory(StrEnum):
    """Define categories used to classify application errors.

    Attributes:
        BUSINESS: Errors caused by business rule violations.
        TECHNICAL: Errors caused by technical or infrastructure failures.
        UNKNOWN: Errors not recognized by the application error handler.
    """
    BUSINESS = "BUSINESS"
    TECHNICAL = "TECHNICAL"
    UNKNOWN = "UNKNOWN"