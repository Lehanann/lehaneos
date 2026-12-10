from lehaneos.core.exceptions.base import LehaneosTechnicalError

class SSHError(LehaneosTechnicalError):
    pass


class SSHConnectionError(SSHError):
    """
    Raised when the SSH connection cannot be established.
    """
    def __init__(self,) -> None:
        super().__init__(
            message="Unable to establish an SSH connection.",
            code="SSH_CONNECTION_FAILED"
        )


class SSHPrivateKeyError(SSHError):
    """
    Raised when the SSH private key cannot be loaded or used.
    """
    def __init__(self,) -> None:
        super().__init__(
            message="Unable to load the SSH private key.",
            code="SSH_PRIVATE_KEY_NOT_LOADED"
        )


class SSHAuthenticationError(SSHError):
    """
    Raised when SSH authentication fails.
    """
    def __init__(self) -> None:
        super().__init__(
            message="SSH authentication failed.",
            code="SSH_AUTHENTICATION_FAILED"
        )


class SSHTimeoutError(SSHError):
    """
    Raised when an SSH connection times out.
    """
    def __init__(self) -> None:
        super().__init__(
            message="SSH connection timed out.",
            code="SSH_CONNECTION_TIMEOUT"
        )


class SSHNotConnectedError(SSHError):
    """
    Raised when attempting to execute a command without an active SSH connection.
    """
    def __init__(self) -> None:
        super().__init__(
            message="SSH connection is not active.",
            code="SSH_CONNECTION_NOT_ACTIVE"
        )

class SSHEncodingError(SSHError):
    """Raised when SSH output cannot be decoded."""
    def __init__(self) -> None:
        super().__init__(
            message="Unable to decode SSH output.",
            code="SSH_OUTPUT_DECODE_FAILED",
        )

class SSHCommandExecutionError(SSHError):
    """Raised when an SSH command execution fails."""
    def __init__(self) -> None:
        super().__init__(
            message="Failed to execute the remote command.",
            code = "SSH_COMMAND_EXECUTION_FAILED"
        )

class SSHUnexpectedError(SSHError):
    """Raised when an SSH command execution fails."""
    def __init__(self) -> None:
        super().__init__(
            message="An unexpected SSH error occurred.",
            code = "SSH_UNEXPECTED_ERROR"
        )