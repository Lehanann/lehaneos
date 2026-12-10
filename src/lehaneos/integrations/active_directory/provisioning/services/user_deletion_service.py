from lehaneos.integrations.active_directory.exceptions import (
    ActiveDirectoryUserNotFoundError,
    ActiveDirectoryUserNotDisabledError,
    ActiveDirectoryUserNotInDisabledOUError,
)

from lehaneos.integrations.active_directory.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.active_directory.provisioning.schemas.user_identity import UserIdentity


class UserDeletionService:
    def __init__(self, active_directory_client: ActiveDirectoryClient) -> None:
        self.active_directory_client = active_directory_client

    def delete(self, username: str) -> UserIdentity:
        """
        Build user deletion payload.

        Args:
            username: Active Directory username.

        Returns:
            UserIdentityLifecycle payload.
        """
        # ======================================================
        # User Identity
        # ======================================================
        # get username on the active directory
        user = self.active_directory_client.search_user(username)
        # Check username if not exists causes an error
        if user is None:
            raise ActiveDirectoryUserNotFoundError(username)

        if not user.is_disabled:
            raise ActiveDirectoryUserNotDisabledError(username)

        if "OU=Disabled" not in user.parent_ou_dn:
            raise ActiveDirectoryUserNotInDisabledOUError(username)

        return UserIdentity(
            username=user.username,
            display_name=user.display_name,
            distinguished_name=user.distinguished_name,
        )
