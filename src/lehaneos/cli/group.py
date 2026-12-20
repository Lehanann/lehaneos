import typer

from lehaneos.cli.dependencies import build_ldap_client
from lehaneos.cli.decorators.handle_errors import handle_errors
from lehaneos.integrations.iam.directory.group_directory_service import GroupDirectoryService

app = typer.Typer()

@app.command("list")
@handle_errors
def list_groups(ou: str = typer.Option(
    ...,"--ou" , help="Active Directory OU"
    )
) -> None:
    """Display security groups from a specified organizational unit.

    Retrieve Active Directory security groups through the IAM directory
    service and display their names and members in the console.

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
        directory_service = GroupDirectoryService(ldap_client)
        groups = directory_service.list_groups(ou)
        typer.secho(f"# ==========================================================", fg=typer.colors.BRIGHT_CYAN, )
        typer.secho(f'# List security groups in Organizational Unit "{ou}"', fg=typer.colors.BRIGHT_CYAN, )
        typer.secho(f"# ==========================================================\n", fg=typer.colors.BRIGHT_CYAN, )
        if not groups:
            typer.secho(f'# No security groups found in organizational unit "{ou}".', fg=typer.colors.BRIGHT_RED, )
        for group in groups:
            typer.secho(f"  <{group.name}>", fg=typer.colors.BRIGHT_WHITE, )
            typer.secho(f"  <{group.distinguished_name}>", fg=typer.colors.BRIGHT_WHITE, )
            typer.secho("  Members:", fg=typer.colors.BRIGHT_WHITE, )
            if not group.members:
                typer.secho("  ✗ \033[3mNo members assigned.\033[23m", fg=typer.colors.BRIGHT_RED)
            else:
                for member in group.members:
                    typer.secho(f"  - {member}", fg=typer.colors.BRIGHT_WHITE, )
            typer.secho()
        typer.secho(f"# ==========================================================", fg=typer.colors.BRIGHT_CYAN, )
    finally:
        ldap_client.disconnect()


@app.command("members")
@handle_errors
def list_members(group_name: str = typer.Option(
    ...,"--group-name" , help="Active Directory security group name."
)) -> None:
    """Display the members of an Active Directory group.

    Retrieve group members through the IAM directory service
    and display their names in the console.

    Args:
        group_name: Name of the Active Directory group to inspect.

    Raises:
        ActiveDirectoryGroupNotFoundError: If the specified group does not exist.
        ActiveDirectoryConnectionError: If the LDAP connection is unavailable.
        ActiveDirectorySearchError: If the LDAP search operation fails.
    """
    ldap_client = build_ldap_client()
    try:
        directory_service = GroupDirectoryService(ldap_client)
        members = directory_service.get_group_members(group_name)
        typer.secho(f"# ==========================================================", fg=typer.colors.BRIGHT_CYAN, )
        typer.secho(f'# List of members in the security group: "{group_name}"', fg=typer.colors.BRIGHT_CYAN, )
        typer.secho(f"# ==========================================================\n", fg=typer.colors.BRIGHT_CYAN, )
        if not members:
            typer.secho(f' ✗ No members assigned to security group. "{group_name}".', fg=typer.colors.BRIGHT_RED, )
        else:
            typer.secho(f"  Members of security group {group_name}:", fg=typer.colors.BRIGHT_WHITE, )
            for member in members:
                typer.echo(f"  - {member}")
        typer.secho(f"# ==========================================================", fg=typer.colors.BRIGHT_CYAN, )
    finally:
        ldap_client.disconnect()