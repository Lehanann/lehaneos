import json
import logging
from pathlib import Path

from pydantic import BaseModel, ValidationError

from lehaneos.core.powershell.exceptions import (
    PowerShellInvalidResponseError,
    PowerShellExecutionError,
)
from lehaneos.core.powershell.powershell_result import PowerShellResult
from lehaneos.core.powershell.powershell_status import PowerShellStatus
from lehaneos.core.ssh.ssh_manager import SSHManager

logger = logging.getLogger(__name__)


class PowerShellRunner:
    """Execute remote PowerShell scripts through an SSH connection.

    Serialize Pydantic parameters into JSON and transmit them
    to PowerShell scripts through standard input.

    Validate the returned JSON against the PowerShellResult schema
    and interpret the reported execution status.
    """
    def __init__(self, ssh_client: SSHManager):
        """Initialize the PowerShell runner.

        Args:
            ssh_client: SSH manager used to execute commands
                on the remote Windows host.
        """
        self.ssh_client = ssh_client

    def run(self, script: Path, parameters: BaseModel) -> PowerShellResult:
        """Execute a remote PowerShell script and validate its response.

        Serialize the provided Pydantic model into JSON and transmit
        the payload through the SSH connection's standard input.

        Parse the script's JSON output into a PowerShellResult and
        interpret its execution status.

        Args:
            script: Path of the PowerShell script on the remote host.
            parameters: Pydantic model containing the script parameters.

        Returns:
            PowerShellResult: Validated PowerShell response for
                successful or warning execution statuses.

        Raises:
            PowerShellInvalidResponseError: If the script output cannot
                be validated as a PowerShellResult.
            PowerShellExecutionError: If the script reports an ERROR status.
        """
        script_name = script
        payload = json.dumps(parameters.model_dump())

        logger.info("Launching PowerShell script: %s", script_name)

        pwsh_command = self._build_command(script)
        self.ssh_client.connect()
        try:
            result = self.ssh_client.execute_command(
                command=pwsh_command, stdin_data=payload
            )
        finally:
            self.ssh_client.disconnect()

        logger.info("Return code: %s", result.exit_status)

        try:
            response = PowerShellResult.model_validate_json(result.stdout)
        except ValidationError as e:
            raise PowerShellInvalidResponseError() from e

        log_message = f"Module={script_name} - Code={response.code} - {response.message}"

        match response.status:
            case PowerShellStatus.SUCCESS:
                logger.info(log_message)

            case PowerShellStatus.WARNING:
                logger.warning(log_message)

            case PowerShellStatus.ERROR:
                raise PowerShellExecutionError()

        return response

    def _build_command(self, script: Path) -> str:
        """Build the command used to execute a remote PowerShell script.

        Construct a PowerShell command using the specified script path
        and the configured execution policy.

        Args:
            script: Path of the PowerShell script on the remote host.

        Returns:
            str: Command string used to invoke the PowerShell script.
        """
        command = f'pwsh.exe -ExecutionPolicy Bypass -File "{script}" '
        return command
