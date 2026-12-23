from enum import StrEnum


class PowerShellStatus(StrEnum):
    """Define execution statuses returned by PowerShell scripts.

    Attributes:
        SUCCESS: The script reports a successful execution.
        WARNING: The script reports a warning condition.
        ERROR: The script reports an execution failure.
    """
    SUCCESS = "success"
    WARNING = "warning"
    ERROR = "error"
