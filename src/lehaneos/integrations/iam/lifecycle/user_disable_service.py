from lehaneos.integrations.iam.exceptions import (
    ActiveDirectoryUserNotFoundError,
    ActiveDirectoryUserAlreadyDisabledError,
    ActiveDirectoryOrganizationUnitNotFoundError,
    ActiveDirectoryUserAlreadyInDisabledOUError,
)
from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.iam.repositories.organisation_repository import \
    OrganizationRepository
from lehaneos.integrations.iam.schemas.user_identity import UserMove

class UserDisableService:
    """Prepare Active Directory user account deactivation data.

    Validate the account state and resolve the target organizational
    unit before constructing the user relocation payload.

    This service does not directly disable or move the account.
    """
    def __init__(
            self,
            active_directory_client: ActiveDirectoryClient,
            organization_repository: OrganizationRepository,
    ) -> None:
        """Initialize the user disable service.

        Args:
            active_directory_client: LDAP client used to retrieve user
                information and resolve organizational units.
            organization_repository: Repository providing organizational
                reference data.
        """
        self.active_directory_client = active_directory_client
        self.organization_repository = organization_repository

    def disable(self, username: str, organizational_unit_name: str) -> UserMove:
        """Build deactivation data for an Active Directory user.

        Validate that the specified account exists, is enabled, and
        is not already located in the Disabled organizational unit.
        Resolve the target organizational unit and prepare the data
        required to move the account.

        Args:
            username: Active Directory logon name (sAMAccountName)
                of the account to disable.
            organizational_unit_name: Name of the target organizational
                unit to which the account will be moved.

        Returns:
            UserMove: Validated user identity and target organizational
                unit information required for the deactivation process.

        Raises:
            ActiveDirectoryUserNotFoundError: If the specified user
                does not exist in Active Directory.
            ActiveDirectoryUserAlreadyDisabledError: If the account
                is already disabled.
            ActiveDirectoryUserAlreadyInDisabledOUError: If the account
                is already located in the Disabled organizational unit.
            ActiveDirectoryOrganizationUnitNotFoundError: If the target
                organizational unit does not exist.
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

        if user.is_disabled:
            raise ActiveDirectoryUserAlreadyDisabledError(username)

        if "OU=Disabled" in user.parent_ou_dn:
            raise ActiveDirectoryUserAlreadyInDisabledOUError(username)

        # ======================================================
        # Organizational unit
        # ======================================================
        #Check organizational unit if not exists causes an error
        organizational_unit = self.active_directory_client.search_organizational_unit(organizational_unit_name)

        if organizational_unit is None:
            raise ActiveDirectoryOrganizationUnitNotFoundError(organizational_unit_name)

        return UserMove(
            username=user.username,
            display_name=user.display_name,
            distinguished_name=user.distinguished_name,
            target_ou_dn=organizational_unit.distinguished_name,
        )