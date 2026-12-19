import typer
from InquirerPy import inquirer
from InquirerPy.base.control import Choice

from lehaneos.cli.constants import DISABLED_OU, ENABLED_OU

from lehaneos.cli.dependencies import build_ldap_client, build_execution_service, \
    build_execution_runner

from lehaneos.integrations.iam.builders.account_identity_builder import (
    AccountIdentityBuilder,
)
from lehaneos.integrations.iam.directory.user_directory_service import UserDirectoryService
from lehaneos.integrations.iam.repositories.job_repository import (
    JobRepository,
)
from lehaneos.integrations.iam.repositories.organisation_repository import (
    OrganizationRepository,
)
from lehaneos.integrations.iam.repositories.service_repository import ServiceRepository
from lehaneos.integrations.iam.lifecycle.user_deletion_service import UserDeletionService
from lehaneos.integrations.iam.lifecycle.user_disable_service import UserDisableService
from lehaneos.integrations.iam.lifecycle.user_enable_service import UserEnableService
from lehaneos.integrations.iam.lifecycle.user_reset_password_service import UserResetPasswordService
from lehaneos.integrations.iam.lifecycle.user_provisioning_service import (
    UserProvisioningService,
)

from lehaneos.cli.decorators.handle_errors import handle_errors

app = typer.Typer()

@app.command("create")
@handle_errors
def create_user(
    firstname: str = typer.Option(..., "--firstname" , help="User First name",),
    lastname: str = typer.Option(..., "--lastname" , help="User Last name",),
) -> None:
    """
    Create a new Active Directory user account.

    The command prompts the operator to select a job
    from the configured catalog, generates the user
    provisioning model and executes the PowerShell
    provisioning workflow.

    Args:
        firstname: User first name.
        lastname: User last name.

    Returns:
        None.
    """
    job_identifier = select_job()

    ldap_client = build_ldap_client()

    provision_user = UserProvisioningService(
        ldap_client,
        JobRepository(),
        OrganizationRepository(),
        ServiceRepository(),
        AccountIdentityBuilder(),
    )

    execution_svc = build_execution_service()
    execution_runner = build_execution_runner()

    plan = execution_svc.get_execution_plan("create_user")

    try:
        provisioning = provision_user.provision(firstname, lastname, job_identifier)
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# Create User Account Active Directory", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"  User: {provisioning.display_name}({provisioning.username})", fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f"  Email: {provisioning.email}", fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f"  Temporary Password: {provisioning.temporary_password}", fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f"# -----------------------------------------------------", fg=typer.colors.BRIGHT_BLUE, )
        response = execution_runner.execute(plan, provisioning)
        typer.secho(f"  ✓ {response.message}: {response.data['user']}", fg=typer.colors.BRIGHT_GREEN,)
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
    finally:
        ldap_client.disconnect()

@app.command("delete")
@handle_errors
def delete_user(username: str = typer.Option(
    ...,"--username" , help="User username")
) -> None:
    """
    Delete an Active Directory user account.

    The command prompts the operator to enter the username to delete the account in Active Directory.

    Args:
        username: User username.

    Returns:
        None.
    """
    ldap_client = build_ldap_client()

    deletion_service = UserDeletionService(ldap_client)

    execution_svc = build_execution_service()
    execution_runner = build_execution_runner()

    plan = execution_svc.get_execution_plan("delete_user")

    try:
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_RED, )
        typer.secho(f"# Delete a Disabled User Account Active Directory ", fg=typer.colors.BRIGHT_RED, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_RED, )
        deleted_user = deletion_service.delete(username)
        response = execution_runner.execute(plan, deleted_user)
        typer.secho(f"  ✓ {response.message}: {response.data['display_name']}({response.data['username']})", fg=typer.colors.BRIGHT_GREEN, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_RED, )
    finally:
        ldap_client.disconnect()


@app.command("disable")
@handle_errors
def disable_user(username: str = typer.Option(
    ...,"--username" , help="User username"
)) -> None:
    """
    Disable an Active Directory user account.

    The command prompts the operator to enter the username to disable the account in Active Directory.

    Args:
        username: User username.

    Returns:
        None.
    """
    ldap_client = build_ldap_client()

    organization_repo = OrganizationRepository()
    disable_service = UserDisableService(ldap_client, organization_repo)

    execution_svc = build_execution_service()
    execution_runner = build_execution_runner()

    plan = execution_svc.get_execution_plan("disable_user")


    try:
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_MAGENTA, )
        typer.secho(f"# Disable User Account Active Directory", fg=typer.colors.BRIGHT_MAGENTA, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_MAGENTA, )
        disabled_user = disable_service.disable(username,DISABLED_OU)
        response = execution_runner.execute(plan, disabled_user)
        typer.secho(f"  ✓ {response.message}: {response.data['display_name']}({response.data['username']})", fg=typer.colors.BRIGHT_GREEN, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_MAGENTA, )
    finally:
        ldap_client.disconnect()

@app.command("enable")
@handle_errors
def enable_user(username: str = typer.Option(
    ...,"--username" , help="User username"
)) -> None:
    """
    Enable an Active Directory user account.

    The command prompts the operator to enter the username to enable the account in Active Directory.

    Args:
        username: User username.

    Returns:
        None.
    """
    ldap_client = build_ldap_client()

    enable_service = UserEnableService(ldap_client)

    execution_svc = build_execution_service()
    execution_runner = build_execution_runner()

    plan = execution_svc.get_execution_plan("enable_user")

    try:
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_CYAN, )
        typer.secho(f"# Ensable User Account Active Directory", fg=typer.colors.BRIGHT_CYAN, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_CYAN, )
        enabled_user = enable_service.enable(username, ENABLED_OU )
        response = execution_runner.execute(plan, enabled_user)
        typer.secho(f"  ✓ {response.message}: {response.data['username']}", fg=typer.colors.BRIGHT_GREEN, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_CYAN, )
    finally:
        ldap_client.disconnect()

@app.command("reset-password")
@handle_errors
def reset_password(username: str = typer.Option(
    ...,"--username" , help="User username"
)) -> None:
    """
    Reset password an Active Directory user account.

    The command prompts the operator to enter the username to reset password of the account in Active Directory.

    Args:
        username: User username.

    Returns:
        None.
    """
    ldap_client = build_ldap_client()

    user_reset_password_service = UserResetPasswordService(ldap_client)

    execution_svc = build_execution_service()
    execution_runner = build_execution_runner()

    plan = execution_svc.get_execution_plan("reset_password")

    try:
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_YELLOW, )
        typer.secho(f"# Reset user password", fg=typer.colors.BRIGHT_YELLOW, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_YELLOW, )
        reset_password_user = user_reset_password_service.reset_password(username)
        typer.secho(f"  New Temporary Password: {reset_password_user.new_password}", fg=typer.colors.BRIGHT_WHITE, )
        response = execution_runner.execute(plan, reset_password_user)
        typer.secho(f"# -----------------------------------------------------", fg=typer.colors.BRIGHT_YELLOW, )
        typer.secho(f"  ✓ {response.message}: {response.data['username']}", fg=typer.colors.GREEN, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_YELLOW, )
    finally:
        ldap_client.disconnect()

@app.command("list")
@handle_errors
def list_users(ou: str = typer.Option(
    ...,"--ou" , help="Active Directory OU"
)) -> None:
    """
    List Active Directory users from a specified organizational unit.

    Retrieve users through the IAM directory service and display
    their names and usernames in the console.

    Args:
        ou: Name of the organizational unit to search.

    Raises:
        ActiveDirectoryConnectionError: If the LDAP connection is unavailable.
        ActiveDirectoryOrganizationUnitNotFoundError: If the specified
            organizational unit does not exist.
        ActiveDirectorySearchError: If the LDAP search operation fails.
    """
    ldap_client = build_ldap_client()

    try:
        directory_service = UserDirectoryService(ldap_client)
        users = directory_service.list_users(ou)

        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_CYAN, )
        typer.secho(f'# List users in Organizational Unit "{ou}"', fg=typer.colors.BRIGHT_CYAN, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_CYAN, )
        if not users:
            typer.secho(f'   Organizational Unit <{ou}> is empty.', fg=typer.colors.BRIGHT_MAGENTA, )
        for user in users:
            display_name = (
                    user.display_name
                    or " ".join(
                part for part in (user.first_name, user.last_name) if part
            )
                    or user.username
            )
            typer.secho(f' - {display_name} ({user.username})', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_CYAN, )
    finally:
        ldap_client.disconnect()

@app.command("show")
@handle_errors
def show_user(
        username: str = typer.Option(
            ...,
            "--username",
            help="User username"
        )
) -> None:
    """
    Display detailed information about an Active Directory user.

    Retrieve a user through the IAM directory service and display
    account information, organizational details, and group memberships.

    Args:
        username: Active Directory logon name (sAMAccountName).

    Raises:
        ActiveDirectoryUserNotFoundError: If the specified user does not exist.
        ActiveDirectoryConnectionError: If the LDAP connection is unavailable.
        ActiveDirectorySearchError: If the LDAP search operation fails.
    """
    ldap_client = build_ldap_client()
    try:
        directory_service = UserDirectoryService(ldap_client)
        user = directory_service.get_user(username)
        typer.secho(f"# -----------------------------------------------------", fg=typer.colors.BLUE, )
        typer.secho(f'#             Detail user "{username}"', fg=typer.colors.BLUE, )
        typer.secho(f"# -----------------------------------------------------", fg=typer.colors.BLUE, )
        typer.secho(f'# - Identity: {user.display_name} ({user.username})', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f'# - Email: {user.email}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f'# - Title: {user.title}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f'# - Company: {user.company}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho('# - Security Groups list: ', fg=typer.colors.BRIGHT_WHITE, )
        for group in user.groups:
            typer.secho(f'#     - {group}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f'# - DN: {user.distinguished_name}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f'# - Department: {user.department}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f'# - Office: {user.office}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f'# - Is disabled: {user.is_disabled}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f'# - User Account control: {user.user_account_control}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f'# - UPN: {user.user_principal_name}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f'# - POUDN: {user.parent_ou_dn}', fg=typer.colors.BRIGHT_WHITE, )
        if user.account_expires is None:
            typer.secho(f'# - Account Expiration: Never', fg=typer.colors.BRIGHT_WHITE, )
        else:
            typer.secho(f'# - Account Expiration: {user.account_expires}', fg=typer.colors.BRIGHT_WHITE, )
        typer.secho(f"# -----------------------------------------------------", fg=typer.colors.BLUE, )

    finally:
        ldap_client.disconnect()

def select_job() -> str:
    """
    Display the available jobs and return the selected job.

    Jobs are loaded from the job repository and displayed
    alphabetically using their title.

    Returns:
        str: Selected job identifier from the job catalog.
    """
    job_repository = JobRepository()

    jobs = job_repository.list_jobs_with_key()

    interactive_choices = [
        Choice(value=job_key, name=job.title)
        for job_key, job in sorted(
            jobs.items(),
            key=lambda item: item[1].title.lower(),
        )
    ]

    return inquirer.select(
        message="Select a job:",
        choices=interactive_choices,
    ).execute()