import typer

from lehaneos.cli.dependencies import (
    build_ldap_client,
    build_execution_service,
    build_execution_runner
)
from lehaneos.integrations.collaborative_share.builders.collaborative_share_builder import CollaborativeShareBuilder
from lehaneos.integrations.collaborative_share.enums.access_mode import CollaborativeShareAccessMode
from lehaneos.integrations.collaborative_share.services.collaborative_share_add_member_service import CollaborativeShareAddMemberService
from lehaneos.integrations.collaborative_share.services.collaborative_share_provisioning_service import CollaborativeShareProvisioningService
from lehaneos.integrations.collaborative_share.services.collaborative_share_remove_member_service import CollaborativeShareRemoveMemberService

from lehaneos.cli.decorators.handle_errors import handle_errors

app = typer.Typer()


@app.command("create")
@handle_errors
def create_share(
        share_name: str = typer.Option(..., "--name", help="Share name"),
        owner_username: str = typer.Option(..., "--username", help="Owner username")
) -> None:

    """
    Create a folder share with acl RW/RO

    The owner username is required.

    Args:
        share_name: Name of the share.
        owner_username: Owner username of the share.
    """

    rw_members = typer.prompt(
        "RW members (comma separated, Optional) ",
        default="",
        show_default=False,
    )
    members_rw = [
        member.strip()
        for member in rw_members.split(",")
        if member.strip()
    ]

    ro_members = typer.prompt(
        "RO members (comma separated, Optional)",
        default="",
        show_default=False,
    )
    members_ro = [
        member.strip()
        for member in ro_members.split(",")
        if member.strip()
    ]

    ldap_client = build_ldap_client()

    provision_collaborative_share = CollaborativeShareProvisioningService(ldap_client, CollaborativeShareBuilder())

    execution_service = build_execution_service()
    execution_runner = build_execution_runner()

    plan = execution_service.get_execution_plan("create_permissions_share")
    plan_share = execution_service.get_execution_plan("create_share")

    try:
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# Create Security Groups in Active Directory", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        provisioning = provision_collaborative_share.provision(share_name, owner_username, members_rw, members_ro)
        response = execution_runner.execute(plan, provisioning)
        typer.secho(f"  ✓ {response.message}: {response.data['share_name']}", fg=typer.colors.BRIGHT_GREEN, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# Create shared folder and apply securities groups", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        response_create_share = execution_runner.execute(plan_share, provisioning)
        typer.secho(f"  ✓ {response_create_share.message}: {response_create_share.data['share_name']}", fg=typer.colors.BRIGHT_GREEN, )
    finally:
        ldap_client.disconnect()

@app.command("add-member")
@handle_errors
def add_member(
        share_name: str = typer.Option(..., "--share-name", help="Share name"),
        username: str = typer.Option(..., "--username", help="Username member"),
        access_mode: CollaborativeShareAccessMode = typer.Option(CollaborativeShareAccessMode.RO, "--access-mode" , help="Access mode"),
) -> None:
    """
    Add new member to Security Group in Active Directory.

    Args:
        share_name: Name share folder
        username: Username member to add security group
        access_mode: Access mode Read-Only(RO) or Read-Write(RW)
    """
    ldap_client = build_ldap_client()

    collaborative_share_add_member_service = CollaborativeShareAddMemberService(ldap_client, CollaborativeShareBuilder())

    execution_service = build_execution_service()
    execution_runner = build_execution_runner()

    plan = execution_service.get_execution_plan("add_member_share")

    try:
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# Add new member in Security Group in Active Directory", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        membership = collaborative_share_add_member_service.add_member(share_name, username, access_mode)
        response = execution_runner.execute(plan, membership)
        typer.secho(f"  ✓ {response.message} User: {response.data["username"]} \n share name: {response.data['share_name']} \n security group: {response.data['group_name']}", fg=typer.colors.BRIGHT_GREEN, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
    finally:
        ldap_client.disconnect()

@app.command("remove-member")
@handle_errors
def remove_member(
        share_name: str = typer.Option(..., "--share-name", help="Share name"),
        username: str = typer.Option(..., "--username", help="Username member"),
) -> None:
    """
    Remove member to Security Group in Active Directory.

    Args:
        share_name: Name share folder
        username: Username member to remove security group.
    """
    ldap_client = build_ldap_client()

    collaborative_share_remove_member_service = CollaborativeShareRemoveMemberService(ldap_client, CollaborativeShareBuilder())

    execution_service = build_execution_service()
    execution_runner = build_execution_runner()

    plan = execution_service.get_execution_plan("remove_member_share")

    try:
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# Remove member in Security Group in Active Directory", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        membership = collaborative_share_remove_member_service.remove_member(share_name, username)
        response = execution_runner.execute(plan, membership)
        typer.secho(
            f"  ✓ {response.message} \n User: {response.data['username']} \n shared folder:{response.data['share_name']} \n security group: {response.data['group_name']}",
            fg=typer.colors.BRIGHT_GREEN,
        )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
    finally:
        ldap_client.disconnect()