from lehaneos.integrations.collaborative_share.enums.access_mode import CollaborativeShareAccessMode
from lehaneos.integrations.iam.exceptions import (
    ActiveDirectoryUserNotFoundError,
    ActiveDirectoryGroupNotFoundError
)
from lehaneos.integrations.collaborative_share.exceptions import (
    CollaborativeShareAccessModeError
)
from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.collaborative_share.builders.collaborative_share_builder import CollaborativeShareBuilder
from lehaneos.integrations.collaborative_share.schemas.collaborative_share_membership import CollaborativeShareMembership


class CollaborativeShareAddMemberService:
    """Prepare membership assignments for collaborative shares.

    Validate the target user and associated Active Directory security
    groups before constructing a collaborative share membership payload.

    This service does not modify group memberships in Active Directory.
    """
    def __init__(
            self,
            active_directory_client: ActiveDirectoryClient,
            collaborative_share_builder: CollaborativeShareBuilder
    ) -> None:
        """Initialize the collaborative share add-member service.

        Args:
            active_directory_client: LDAP client used to validate users
                and Active Directory security groups.
            collaborative_share_builder: Builder used to generate
                collaborative share resource identifiers.
        """
        self.active_directory_client = active_directory_client
        self.collaborative_share_builder = collaborative_share_builder

    def add_member(
            self,
            share_name: str,
            username: str,
            access_mode: CollaborativeShareAccessMode
    ) -> CollaborativeShareMembership:
        """Prepare a membership assignment for a collaborative share.

        Validate that the specified user and both associated security
        groups exist, then select the group matching the requested
        access mode.

        Args:
            share_name: Name of the collaborative share.
            username: Active Directory logon name (sAMAccountName)
                of the user to add.
            access_mode: Requested access mode (RO or RW).

        Returns:
            CollaborativeShareMembership: Validated membership data
                containing the share name, selected group, and username.

        Raises:
            ActiveDirectoryUserNotFoundError: If the specified user
                does not exist in Active Directory.
            ActiveDirectoryGroupNotFoundError: If either associated
                security group does not exist.
            CollaborativeShareAccessModeError: If the access mode
                is not supported.
            ActiveDirectoryConnectionError: If the LDAP connection
                is unavailable.
            ActiveDirectorySearchError: If an LDAP search fails.
        """
        self._ensure_user_exists(username)

        group_rw, group_ro, _ = self.collaborative_share_builder.build_resources(share_name)

        self._ensure_groups_exist(group_rw,group_ro)

        group_name = self._resolve_group(access_mode,group_rw,group_ro)

        return CollaborativeShareMembership(
            share_name=share_name,
            group_name=group_name,
            username=username,
        )

    def _ensure_user_exists(self, username: str) -> None:
        """Verify that the specified Active Directory user exists.

        Args:
            username: Active Directory logon name (sAMAccountName).

        Raises:
            ActiveDirectoryUserNotFoundError: If the user does not exist.
            ActiveDirectoryConnectionError: If the LDAP connection is unavailable.
            ActiveDirectorySearchError: If the LDAP search fails.
        """
        if not self.active_directory_client.user_exists(username):
            raise ActiveDirectoryUserNotFoundError(username)


    def _ensure_groups_exist(
            self,
            *group_names: str
    ) -> None:
        """Verify that all specified Active Directory groups exist.

        Args:
            *group_names: Names of the security groups to validate.

        Raises:
            ActiveDirectoryGroupNotFoundError: If any specified group
                does not exist.
            ActiveDirectoryConnectionError: If the LDAP connection
                is unavailable.
            ActiveDirectorySearchError: If an LDAP search fails.
        """
        for group_name in group_names:
            if not self.active_directory_client.group_exists(group_name):
                raise ActiveDirectoryGroupNotFoundError(group_name)

    @staticmethod
    def _resolve_group(
        access_mode: CollaborativeShareAccessMode,
        group_rw: str,
        group_ro: str
    ) -> str:
        """Select the security group matching the requested access mode.

        Args:
            access_mode: Requested collaborative share access mode.
            group_rw: Name of the read/write security group.
            group_ro: Name of the read-only security group.

        Returns:
            str: Name of the security group associated with the access mode.

        Raises:
            CollaborativeShareAccessModeError: If the requested
                access mode is not supported.
        """
        match access_mode:
            case CollaborativeShareAccessMode.RW:
                return group_rw
            case CollaborativeShareAccessMode.RO:
                return group_ro
            case _:
                raise CollaborativeShareAccessModeError(access_mode)