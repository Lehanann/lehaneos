from lehaneos.integrations.iam.exceptions import (
    ActiveDirectoryUserNotFoundError,
    ActiveDirectoryGroupNotFoundError
)

from lehaneos.integrations.collaborative_share.exceptions import CollaborativeShareMemberNotFoundError
from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.collaborative_share.builders.collaborative_share_builder import CollaborativeShareBuilder
from lehaneos.integrations.collaborative_share.schemas.collaborative_share_membership import CollaborativeShareMembership

class CollaborativeShareRemoveMemberService:
    """Prepare membership removal operations for collaborative shares.

    Validate the target user and associated Active Directory security
    groups before identifying the membership to remove.

    This service does not directly modify Active Directory memberships.
    """
    def __init__(self, active_directory_client: ActiveDirectoryClient, collaborative_share_builder: CollaborativeShareBuilder):
        """Initialize the collaborative share remove-member service.

        Args:
            active_directory_client: LDAP client used to validate users,
                security groups, and group memberships.
            collaborative_share_builder: Builder used to generate
                collaborative share resource identifiers.
        """
        self.active_directory_client = active_directory_client
        self.collaborative_share_builder = collaborative_share_builder

    def remove_member(self, share_name: str, username: str) -> CollaborativeShareMembership:
        """Prepare the removal of a user from a collaborative share group.

        Validate that the specified user and both associated security
        groups exist.

        Check read/write membership first, followed by read-only
        membership, and select the first matching group.

        Args:
            share_name: Name of the collaborative share.
            username: Active Directory logon name (sAMAccountName)
                of the user to remove.

        Returns:
            CollaborativeShareMembership: Membership data identifying
                the group from which the user should be removed.

        Raises:
            ActiveDirectoryUserNotFoundError: If the specified user
                does not exist.
            ActiveDirectoryGroupNotFoundError: If either associated
                security group does not exist.
            CollaborativeShareMemberNotFoundError: If the user does not
                belong to either associated group.
            ActiveDirectoryConnectionError: If the LDAP connection
                is unavailable.
            ActiveDirectorySearchError: If an LDAP search fails.
        """
        self._ensure_user_exists(username)

        group_rw, group_ro, _ = self.collaborative_share_builder.build_resources(share_name)

        self._ensure_groups_exist(group_rw, group_ro)

        if self.active_directory_client.is_member_of(username, group_rw):
            return CollaborativeShareMembership(
                share_name=share_name,
                group_name=group_rw,
                username=username,

            )
        elif self.active_directory_client.is_member_of(username, group_ro):
            return CollaborativeShareMembership(
                share_name=share_name,
                group_name=group_ro,
                username=username,
            )
        else:
            raise CollaborativeShareMemberNotFoundError(username)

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

    def _ensure_groups_exist(self, *group_names: str) -> None:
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
