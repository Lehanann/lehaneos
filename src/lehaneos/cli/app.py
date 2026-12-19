import typer

from lehaneos.cli.user import app as app_user
from lehaneos.cli.share import app as share_app
from lehaneos.cli.group import app as group
from lehaneos.core.logging_config import configure_logging

configure_logging()

app = typer.Typer()

app.add_typer(app_user, name="user")
app.add_typer(share_app, name="share")
app.add_typer(group, name="group")