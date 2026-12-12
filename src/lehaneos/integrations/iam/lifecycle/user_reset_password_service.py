from lehaneos.core.security.password_generator import PasswordGenerator

from lehaneos.integrations.iam.exceptions import (
    ActiveDirectoryUserNotFoundError
)
from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.iam.schemas.user_identity import UserResetPassword

class UserResetPasswordService:

    def __init__(self, active_directory_client: ActiveDirectoryClient):
        self.active_directory_client = active_directory_client

    def reset_password(self, username: str) -> UserResetPassword:
        """
        Build user password reset payload.

        Args:
            username: Active Directory username.

        Returns:
            UserResetPassword payload.
        """
        # ======================================================
        # User Identity
        # ======================================================
        # get username on the active directory
        user = self.active_directory_client.search_user(username)
        # Check username if not exists causes an error
        if user is None:
            raise ActiveDirectoryUserNotFoundError(username)

        return UserResetPassword(
            username=user.username,
            display_name=user.display_name,
            new_password=PasswordGenerator.generate()
        )