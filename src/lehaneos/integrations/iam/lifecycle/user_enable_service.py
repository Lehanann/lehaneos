from lehaneos.integrations.iam.exceptions import (
    ActiveDirectoryUserNotFoundError,
    ActiveDirectoryOrganizationUnitNotFoundError,
    ActiveDirectoryUserNotDisabledError,
    ActiveDirectoryUserNotInDisabledOUError,
)

from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.iam.schemas.user_identity import UserMove

class UserEnableService:
    """Prepare Active Directory user account reactivation data.

    Validate that the target account exists, is disabled, and belongs
    to the designated Disabled organizational unit.

    Resolve the destination organizational unit and construct the
    user relocation payload without modifying Active Directory.
    """
    def __init__(self, active_directory_client: ActiveDirectoryClient):
        """Initialize the user enable service.

        Args:
            active_directory_client: LDAP client used to retrieve user
                information and resolve organizational units.
        """
        self.active_directory_client = active_directory_client


    def enable(self, username: str, organization_unit_name: str) -> UserMove:
        """Build reactivation data for a disabled Active Directory user.

        Validate that the specified account exists, is disabled, and
        is located in the Disabled organizational unit.

        Resolve the destination organizational unit and prepare the
        data required to move and reactivate the account.

        Args:
            username: Active Directory logon name (sAMAccountName)
                of the account to reactivate.
            organization_unit_name: Name of the destination
                organizational unit.

        Returns:
            UserMove: Validated user identity and destination
                organizational unit information required for reactivation.

        Raises:
            ActiveDirectoryUserNotFoundError: If the specified user
                does not exist in Active Directory.
            ActiveDirectoryUserNotDisabledError: If the account
                is not disabled.
            ActiveDirectoryUserNotInDisabledOUError: If the account
                is not located in the Disabled organizational unit.
            ActiveDirectoryOrganizationUnitNotFoundError: If the
                destination organizational unit does not exist.
            ActiveDirectoryConnectionError: If the LDAP connection
                is unavailable.
            ActiveDirectorySearchError: If an LDAP search fails.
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
            raise ActiveDirectoryUserNotDisabledError(user.username)

        if not "OU=Disabled" in user.parent_ou_dn:
            raise ActiveDirectoryUserNotInDisabledOUError(user.username)

        # ======================================================
        # Organizational unit
        # ======================================================
        # Check organizational unit if not exists causes an error
        organizational_unit = self.active_directory_client.search_organizational_unit(organization_unit_name)
        # Check organizational unit if not exists causes an error
        if organizational_unit is None:
            raise ActiveDirectoryOrganizationUnitNotFoundError(organization_unit_name)

        return UserMove(
            username=user.username,
            display_name=user.display_name,
            distinguished_name=user.distinguished_name,
            target_ou_dn=organizational_unit.distinguished_name,
        )