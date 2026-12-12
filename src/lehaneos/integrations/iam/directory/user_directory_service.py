
from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.iam.schemas.ad_user import ADUser


class UserDirectoryService:
    """Provide read-only access to Active Directory user information."""

    def __init__(self, active_directory_client: ActiveDirectoryClient):
        """Initialize the user directory service.

        Args:
            active_directory_client: LDAP client used to retrieve
                Active Directory user information.
        """
        self.active_directory_client = active_directory_client


    def list_users(self, search_base: str) -> list[ADUser]:
        """Retrieve users from the specified organizational unit.

        Args:
            search_base: Name of the organizational unit to search.

        Returns:
            list[ADUser]: Users found in the organizational unit,
                or an empty list if no users match.

        Raises:
            ActiveDirectoryConnectionError: If the LDAP connection is unavailable.
            ActiveDirectoryOrganizationUnitNotFoundError: If the specified
                organizational unit does not exist.
            ActiveDirectorySearchError: If the LDAP search operation fails.
        """
        users = self.active_directory_client.search_users(search_base)
        return users