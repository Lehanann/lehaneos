from pydantic import BaseModel
from pathlib import Path

from lehaneos.core.powershell.powershell_result import PowerShellResult
from lehaneos.settings.settings import settings
from lehaneos.core.ssh.ssh_manager import SSHManager
from lehaneos.core.execution.schemas.execution_plan import ExecutionPlan
from lehaneos.core.powershell.powershell_runner import PowerShellRunner
from lehaneos.core.execution.exceptions import ExecutionUnsupportedRunnerError

class ExecutionRunner:
    """Dispatch infrastructure execution plans to supported runners.

    Select the execution mechanism based on the runner and transport
    defined in the execution plan.

    Currently support remote PowerShell execution over SSH.
    """
    def execute(self, plan: ExecutionPlan, parameters: BaseModel) -> PowerShellResult:
        """Execute an infrastructure action using the configured runner.

        Select the appropriate execution mechanism from the execution
        plan and delegate the operation to the corresponding runner.

        Args:
            plan: Resolved execution plan containing the target,
                transport, runner, and script information.
            parameters: Pydantic model containing the execution parameters.

        Returns:
            PowerShellResult: Result returned by the remote PowerShell script.

        Raises:
            ExecutionUnsupportedRunnerError: If the runner and transport
                combination is not supported.
        """
        if plan.runner == "powershell" and plan.transport == "ssh":
            powershell_runner = PowerShellRunner(SSHManager(
                host=plan.host,
                port=settings.ssh_port,
                username=settings.ssh_username,
                key_filename=settings.ssh_private_key,
                encoding=settings.ssh_encoding,
            ))
            return powershell_runner.run(Path(plan.script), parameters)
        raise ExecutionUnsupportedRunnerError(plan.runner)