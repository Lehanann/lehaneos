from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.iam.schemas.ad_group import ADGroup


class GroupDirectoryService:
    """Provide read-only access to Active Directory group information."""

    def __init__(self, active_directory_client: ActiveDirectoryClient) -> None:
        """
        Initialize the group directory service.

        Args:
            active_directory_client: LDAP client used to retrieve
                Active Directory group information.
        """
        self.active_directory_client = active_directory_client

    def list_groups(self, search_base: str) -> list[ADGroup]:
        """
        Retrieve security groups from a specified organizational unit.

        Args:
            search_base: Name of the organizational unit to search.

        Returns:
            list[ADGroup]: Security groups found in the specified organizational unit,
                or an empty list if none match.

        Raises:
            ActiveDirectoryConnectionError: If the LDAP connection is unavailable.
            ActiveDirectoryOrganizationUnitNotFoundError: If the specified
                organizational unit does not exist.
            ActiveDirectorySearchError: If the LDAP search operation fails.
        """
        groups = self.active_directory_client.search_groups(search_base)
        return groups
