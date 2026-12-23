import paramiko
from paramiko.ssh_exception import NoValidConnectionsError, PasswordRequiredException, AuthenticationException

from lehaneos.core.ssh.exceptions import (
    SSHConnectionError,
    SSHEncodingError,
    SSHUnexpectedError,
    SSHNotConnectedError,
    SSHPrivateKeyError,
    SSHTimeoutError,
    SSHAuthenticationError,
)
from lehaneos.core.ssh.ssh_result import SSHResult


class SSHManager:
    """Manage SSH connections and remote command execution.

    Establish authenticated SSH sessions using Paramiko, execute
    remote commands, and return standardized SSHResult objects.

    Translate supported connection and execution failures into
    LehanEOS-specific technical exceptions.
    """

    def __init__(
        self,
        host: str,
        username: str,
        password: str | None = None,
        key_filename: str | None = None,
        port: int = 22,
        encoding: str = "utf-8",
    ) -> None:
        """Initialize the SSH manager.

        Args:
            host: Hostname or network address of the remote server.
            username: Username used for SSH authentication.
            password: Optional SSH authentication password.
            key_filename: Optional path to the SSH private key.
            port: SSH service port. Defaults to 22.
            encoding: Character encoding used to decode remote output.
                Defaults to UTF-8.
        """
        self.host = host
        self.username = username
        self.password = password
        self.key_filename = key_filename
        self.port = port
        self.encoding = encoding
        self._client: paramiko.SSHClient | None = None

    def connect(self) -> None:
        """Establish an authenticated SSH connection.

        Create a Paramiko SSH client and authenticate using the
        configured credentials or private key.

        If a client instance already exists, return without
        attempting a new connection.

        Raises:
            SSHTimeoutError: If the connection attempt times out.
            SSHConnectionError: If the remote host cannot be reached.
            SSHPrivateKeyError: If the private key cannot be loaded.
            SSHAuthenticationError: If SSH authentication fails.
            SSHUnexpectedError: If an unexpected connection error occurs.
        """
        if self._client is not None:
            return
        try:
            self._client = paramiko.SSHClient()
            self._client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            self._client.connect(
                hostname=self.host,
                port=self.port,
                username=self.username,
                password=self.password,
                key_filename=self.key_filename,
                timeout=10,
            )
        except TimeoutError as e:
            self._client = None
            raise SSHTimeoutError() from e

        except NoValidConnectionsError as e:
            self._client = None
            raise SSHConnectionError() from e

        except PasswordRequiredException as e:
            self._client = None
            raise SSHPrivateKeyError() from e

        except AuthenticationException as e:
            raise SSHAuthenticationError() from e

        except Exception as e:
            self._client = None
            raise SSHUnexpectedError() from e

    def execute_command(self, command: str, stdin_data: str | None = None) -> SSHResult:
        """Execute a command on the connected remote SSH server.

        Optionally transmit input data through standard input,
        then collect and decode standard output and standard error.

        Args:
            command: Command to execute on the remote server.
            stdin_data: Optional text transmitted to standard input.

        Returns:
            SSHResult: Decoded standard output, standard error,
                and remote command exit status.

        Raises:
            SSHNotConnectedError: If no SSH client is available.
            SSHEncodingError: If the remote output cannot be decoded
                using the configured character encoding.
        """
        if self._client is None:
            raise SSHNotConnectedError()

        try:
            stdin, stdout, stderr = self._client.exec_command(command)

            if stdin_data:
                stdin.write(stdin_data)
                stdin.flush()
                stdin.channel.shutdown_write()

            stdout_bytes = stdout.read()
            stderr_bytes = stderr.read()
            exit_status = stdout.channel.recv_exit_status()

            return SSHResult(
                stdout=stdout_bytes.decode(self.encoding),
                stderr=stderr_bytes.decode(self.encoding),
                exit_status=exit_status,
            )

        except UnicodeDecodeError as e:
            raise SSHEncodingError() from e

    def disconnect(self) -> None:
        """Close the active SSH connection.

        If no connection exists, perform no action.
        """
        if self._client:
            self._client.close()
            self._client = None
