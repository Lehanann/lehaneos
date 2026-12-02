from lehaneos.core.execution.runners.execution_runner import ExecutionRunner
from lehaneos.core.execution.schemas.execution_plan import ExecutionPlan
from lehaneos.core.execution.services.execution_service import ExecutionService
from lehaneos.core.powershell.powershell_runner import PowerShellRunner
from lehaneos.core.ssh.ssh_manager import SSHManager
from lehaneos.integrations.active_directory.ldap_client import ActiveDirectoryClient
from lehaneos.settings.settings import settings
from lehaneos.core.execution.repositories.target_repository import ExecutionTargetRepository
from lehaneos.core.execution.repositories.action_repository import ExecutionActionRepository

def build_ldap_client() -> ActiveDirectoryClient:
    ldap_client = ActiveDirectoryClient()
    ldap_client.connect()
    return ldap_client

def build_pwsh_runner() -> PowerShellRunner:
    return PowerShellRunner(
        SSHManager(
            host=settings.ssh_host,
            port=settings.ssh_port,
            username=settings.ssh_username,
            key_filename=settings.ssh_private_key,
            encoding=settings.ssh_encoding,
        )
    )

def build_execution_service() -> ExecutionService:
    return ExecutionService(
        ExecutionTargetRepository(),
        ExecutionActionRepository()
    )

def build_execution_runner() -> ExecutionRunner:
    return ExecutionRunner()