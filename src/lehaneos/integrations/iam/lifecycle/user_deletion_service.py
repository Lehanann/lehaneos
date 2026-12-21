from lehaneos.integrations.iam.exceptions import (
    ActiveDirectoryUserNotFoundError,
    ActiveDirectoryUserNotDisabledError,
    ActiveDirectoryUserNotInDisabledOUError,
)

from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.iam.schemas.user_identity import UserIdentity


class UserDeletionService:
    """Prepare Active Directory user account deletion data.

    Validate that the target account exists, is disabled, and belongs
    to the designated Disabled organizational unit.

    This service does not delete the account from Active Directory.
    """
    def __init__(self, active_directory_client: ActiveDirectoryClient) -> None:
        """Initialize the user deletion service.

        Args:
            active_directory_client: LDAP client used to retrieve and
                validate Active Directory user information.
        """
        self.active_directory_client = active_directory_client

    def delete(self, username: str) -> UserIdentity:
        """Build deletion data for a disabled Active Directory user.

        Validate that the specified account exists, is disabled, and
        is located in the designated Disabled organizational unit.

        Args:
            username: Active Directory logon name (sAMAccountName)
                of the account to delete.

        Returns:
            UserIdentity: Validated user identity data required
                to execute the account deletion.

        Raises:
            ActiveDirectoryUserNotFoundError: If the specified user
                does not exist in Active Directory.
            ActiveDirectoryUserNotDisabledError: If the account
                is not disabled.
            ActiveDirectoryUserNotInDisabledOUError: If the account
                is not located in the Disabled organizational unit.
            ActiveDirectoryConnectionError: If the LDAP connection
                is unavailable.
            ActiveDirectorySearchError: If the LDAP search fails.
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
