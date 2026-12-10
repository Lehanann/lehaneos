import typer
import logging

from lehaneos.core.enums.error_category import ErrorCategory
from lehaneos.core.error_handling.error_handler import error_handler
from functools import wraps

logger = logging.getLogger(__name__)

def handle_errors(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as ex:
            error_response = error_handler(ex)
            match error_response.category:
                case ErrorCategory.BUSINESS:
                    typer.secho("")
                    typer.secho(
                        f'✗ --- {error_response.category} ERROR --- ✗\n'
                        f'   Code: {error_response.code}\n'
                        f'   Type: <{error_response.exception_type}>\n'
                        f'   Message: {error_response.message}',
                        fg=typer.colors.BRIGHT_RED)

                case ErrorCategory.TECHNICAL:
                    logger.error(
                        "Category=[%s] - Code=[%s ERROR] - Type=<%s> - Message=%s",
                         error_response.category, error_response.code, error_response.exception_type, error_response.message
                    )
                    typer.secho(
                        f'⚠️ --- {error_response.category} ERROR --- ⚠️\n'
                        f'   Code: {error_response.code}\n'
                        f'   Type: <{error_response.exception_type}>\n'
                        f'   Message: {error_response.message}',
                        fg=typer.colors.BRIGHT_YELLOW
                    )

                case ErrorCategory.UNKNOWN:
                    logger.exception(
                        "Category=[%s] - Code=[%s ERROR] - Type=<%s> - Message=%s",
                         error_response.category, error_response.code, error_response.exception_type, error_response.message
                    )
                    typer.secho(
                        f' ⚠️ --- {error_response.category} ERROR --- ⚠\n'
                        f'   Code: {error_response.code}\n'
                        f'   Type: <{error_response.exception_type}>\n'
                        f'   Message: {error_response.message}',
                        fg=typer.colors.BRIGHT_RED
                    )

    return wrapper