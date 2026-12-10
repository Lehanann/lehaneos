from pydantic import BaseModel
from pathlib import Path

from lehaneos.core.powershell.powershell_result import PowerShellResult
from lehaneos.settings.settings import settings
from lehaneos.core.ssh.ssh_manager import SSHManager
from lehaneos.core.execution.schemas.execution_plan import ExecutionPlan
from lehaneos.core.powershell.powershell_runner import PowerShellRunner
from lehaneos.core.execution.exceptions import ExecutionUnsupportedRunnerError

class ExecutionRunner:

    def execute(self, plan: ExecutionPlan, parameters: BaseModel) -> PowerShellResult:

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