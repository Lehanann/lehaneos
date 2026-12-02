import typer

from lehaneos.cli.constants import CREATE_SHARE_SCRIPT

from lehaneos.cli.dependencies import build_ldap_client, build_pwsh_runner, build_execution_service, \
    build_execution_runner
from lehaneos.integrations.collaborative_share.builders.collaborative_share_builder import CollaborativeShareBuilder
from lehaneos.integrations.collaborative_share.services.collaborative_share_provisioning_service import CollaborativeShareProvisioningService



app = typer.Typer()


@app.command("create")
def create_share(
        share_name: str = typer.Option(..., "--name", help="Share name"),
        owner_username: str = typer.Option(..., "--username", help="Owner username")
) -> None:

    """
    Create a folder share with acl RW/RO

    For description, the owner username must be provided.

    Args:
        share_name: Name of the share.
        owner_username: Owner username of the share.

    Returns:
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
    # pwsh_runner = build_pwsh_runner()

    provision_collaborative_share = CollaborativeShareProvisioningService(ldap_client, CollaborativeShareBuilder())

    execution_svc = build_execution_service()
    execution_runner = build_execution_runner()

    plan = execution_svc.get_execution_plan("create_permissions_share")
    plan_share = execution_svc.get_execution_plan("create_share")

    try:
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# Create Securities Groups in Active Directory", fg=typer.colors.BRIGHT_BLUE, )
        typer.secho(f"# =====================================================", fg=typer.colors.BRIGHT_BLUE, )
        provisioning = provision_collaborative_share.provision(share_name, owner_username, members_rw, members_ro)
        # response = pwsh_runner.run(CREATE_SHARE_SCRIPT, provisioning)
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
