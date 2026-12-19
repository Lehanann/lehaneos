import logging
from typing import Literal

from ldap3 import ALL, Connection, Entry, Server, SUBTREE
from ldap3.utils.conv import escape_filter_chars

from lehaneos.integrations.iam.exceptions import (
    ActiveDirectoryConnectionError,
    ActiveDirectoryGroupNotFoundError,
    ActiveDirectoryUserNotFoundError,
    ActiveDirectorySearchError,
    ActiveDirectoryOrganizationUnitNotFoundError
)
from lehaneos.integrations.iam.mappers import ADGroupMapper, ADUserMapper, ADOrganizationalUnitMapper
from lehaneos.integrations.iam.schemas.ad_group import ADGroup
from lehaneos.integrations.iam.schemas.ad_user import ADUser
from lehaneos.integrations.iam.schemas.ad_organizational_unit import ADOrganizationalUnit
from lehaneos.settings.settings import settings

logger = logging.getLogger(__name__)

SearchScopeType = Literal["SUBTREE", "BASE", "LEVEL"]

class ActiveDirectoryClient:

    LDAP_MATCHING_RULE_BIT_AND = "1.2.840.113556.1.4.803"
    AD_SECURITY_GROUP_FLAG = -2147483648

    def __init__(self) -> None:
        self.connection: Connection | None = None
        self.server: Server = Server(settings.ad_server, get_info=ALL)
        self.ad_username: str = settings.ad_username

    def connect(self) -> None:
        """
        Establish a connection to the LDAP server.

        Raises:
            ActiveDirectoryConnectionError:
                If the connection cannot be established.
        """
        if self.connection is None:
            self.connection = Connection(
                self.server,
                user=self.ad_username,
                password=settings.ad_password.get_secret_value(),
            )
            if not self.connection.bind():
                logger.error("Unable to connect to LDAP Server")
                raise ActiveDirectoryConnectionError()
            logger.info("Connected to LDAP Server")
        else:
            logger.info("LDAP Server already connected")

    # =================================================================================
    # Base Search
    # =================================================================================
    def search(
        self,
        search_base: str,
        search_filter: str,
        attributes: list[str] | None = None,
        scope: SearchScopeType = SUBTREE
    ) -> list[Entry]:
        """
        Search for LDAP entries matching the specified criteria.

        Args:
            search_base: Distinguished name of the search base.
            search_filter: LDAP filter used to select matching entries.
            attributes: Attributes to retrieve. Defaults to all user attributes.
            scope: LDAP search scope defining which entries are searched.

        Returns:
            list[Entry]: Matching LDAP entries, or an empty list if no
                entries match the search criteria.

        Raises:
            ActiveDirectoryConnectionError: If no LDAP connection is available.
            ActiveDirectorySearchError: If the LDAP search operation fails.
        """
        if self.connection is None:
            raise ActiveDirectoryConnectionError()
        if attributes is None:
            attributes = ["*"]
        self.connection.search(
            search_base=search_base,
            search_filter=search_filter,
            attributes=attributes,
            search_scope=scope
        )
        result_code = self.connection.result["result"]
        if result_code != 0:
            raise ActiveDirectorySearchError(result_code)

        return self.connection.entries

    # =================================================================================
    # User operations
    # =================================================================================
    def search_user(self, username: str) -> ADUser | None:
        """
        Search for a user in Active Directory.

        Args:
            username: User logon name (sAMAccountName).

        Returns:
            ADUser | None: The matching user, or None if no user is found.

        Raises:
            ActiveDirectoryConnectionError: If no LDAP connection is available.
            ActiveDirectorySearchError: If the LDAP search operation fails.
        """
        safe_username = escape_filter_chars(username)
        entries = self.search(settings.full_root_ou, f"(sAMAccountName={safe_username})")
        if not entries:
            return None
        return ADUserMapper.entry_to_user(entries[0])

    def search_users(self, search_base: str) -> list[ADUser]:
        """
        Retrieve Active Directory users from a specified organizational unit.

        Searches the specified organizational unit and its child containers.

        Args:
            search_base: Name of the organizational unit to search,
                such as "Users".

        Returns:
            list[ADUser]: Users found within the specified organizational
                unit, or an empty list if no users match.

        Raises:
            ActiveDirectoryConnectionError: If no LDAP connection is available.
            ActiveDirectoryOrganizationUnitNotFoundError: If the specified organizational unit does not exist.
            ActiveDirectorySearchError: If the LDAP search fails for another reason.
        """
        users_list = []
        try:
            entries = self.search(f'OU={search_base},{settings.full_root_ou}', "(&(objectCategory=person)(objectClass=user))")
            for entry in entries:
                users_list.append(ADUserMapper.entry_to_user(entry))
            return users_list
        except ActiveDirectorySearchError as exc:
            if exc.result_code == 32:
                raise ActiveDirectoryOrganizationUnitNotFoundError(
                    search_base
                ) from exc
            raise

    def user_exists(self, username: str) -> bool:
        """
        Check whether a user exists.

        Args:
            username: User logon name (sAMAccountName).

        Returns:
            True if the user exists, otherwise False.
        """
        return self.search_user(username) is not None

    def get_user_groups(self, username: str) -> list[str]:
        """
        Retrieve all groups assigned to a user.

        Args:
            username: User logon name.

        Returns:
            A list containing the names of all groups the user belongs to.

        Raises:
            ActiveDirectoryUserNotFoundError:
                If the specified user does not exist.
        """
        user = self.search_user(username)
        if user is None:
            raise ActiveDirectoryUserNotFoundError(username)
        return user.groups

    # =================================================================================
    # Group operations
    # =================================================================================
    def search_group(self, group_name: str) -> ADGroup | None:
        """
        Search for a group in Active Directory.

        Args:
            group_name: Group common name.

        Returns:
            ADGroup | None: The matching group, or None if no group is found.

        Raises:
            ActiveDirectoryConnectionError: If no LDAP connection is available.
            ActiveDirectorySearchError: If the LDAP search operation fails.
        """
        safe_group_name = escape_filter_chars(group_name)
        entries = self.search(
            settings.groups_dn, f"(&(objectClass=group)(cn={safe_group_name}))"
        )
        if not entries:
            return None
        return ADGroupMapper.entry_to_group(entries[0])

    def search_groups(self, search_base: str) -> list[ADGroup]:
        """Retrieve security groups from a specified organizational unit.

        Search the specified organizational unit and its child containers
        for Active Directory security groups.

        Args:
            search_base: Name of the organizational unit to search,
                such as "Services".

        Returns:
            list[ADGroup]: Security groups found in the organizational unit,
                or an empty list if no groups match.

        Raises:
            ActiveDirectoryConnectionError: If no LDAP connection is available.
            ActiveDirectoryOrganizationUnitNotFoundError: If the specified
                organizational unit does not exist.
            ActiveDirectorySearchError: If the LDAP search operation fails
                for another reason.
        """
        groups_list = []
        try:
            # Match Active Directory security groups using the security-enabled
            # flag in the groupType attribute and the LDAP bitwise AND rule.
            # Reference: Microsoft Learn - Searching for Groups by Scope or Type.
            entries = self.search(
                f"OU={search_base},{settings.groups_dn}",
                f"(&(objectCategory=group)(groupType:{self.LDAP_MATCHING_RULE_BIT_AND}:={self.AD_SECURITY_GROUP_FLAG}))")
            for entry in entries:
                groups_list.append(ADGroupMapper.entry_to_group(entry))
            return groups_list
        except ActiveDirectorySearchError as exc:
            if exc.result_code == 32:
                raise ActiveDirectoryOrganizationUnitNotFoundError(
                    search_base
                ) from exc
            raise


    def group_exists(self, group_name: str) -> bool:
        """
        Check whether a group exists.

        Args:
            group_name: Group common name.

        Returns:
            True if the group exists, otherwise False.
        """
        return self.search_group(group_name) is not None

    def get_group_members(self, group_name: str) -> list[str]:
        """
        Retrieve all members of a group.

        Args:
            group_name: Group common name.

        Returns:
            A list containing the names of the group's members.

        Raises:
            ActiveDirectoryGroupNotFoundError:
                If the specified group does not exist.
        """
        group = self.search_group(group_name)
        if group is None:
            raise ActiveDirectoryGroupNotFoundError(group_name)
        return group.members

    def is_member_of(self, username: str, group_name: str) -> bool:
        """
        Check whether a user belongs to a group.

        Args:
            username: User logon name (sAMAccountName).
            group_name: Group common name.

        Returns:
            True if the user belongs to the group, otherwise False.

        Raises:
            ActiveDirectoryUserNotFoundError:
                If the specified user does not exist.
            ActiveDirectoryGroupNotFoundError:
                If the specified group does not exist.
        """
        user = self.search_user(username)
        if user is None:
            raise ActiveDirectoryUserNotFoundError(username)
        group = self.search_group(group_name)
        if group is None:
            raise ActiveDirectoryGroupNotFoundError(group_name)
        return user.distinguished_name in group.members_dn

    # =================================================================================
    # Organizational unit operations
    # =================================================================================
    def search_organizational_unit(self,ou_name:str) -> ADOrganizationalUnit | None:
        """
        Search for an organizational unit in Active Directory.

        Args:
            ou_name: Organizational unit name.

        Returns:
            ADOrganizationalUnit | None: The matching organizational unit,
                or None if no matching entry is found.

        Raises:
            ActiveDirectoryConnectionError: If no LDAP connection is available.
            ActiveDirectorySearchError: If the LDAP search operation fails.
        """
        safe_ou_name = escape_filter_chars(ou_name)
        entries = self.search(
            settings.full_root_ou,f"(&(objectClass=organizationalUnit)(ou={safe_ou_name}))"
        )
        if not entries:
            return None
        return ADOrganizationalUnitMapper.entry_to_organizational_unit(entries[0])

    def organizational_unit_exists(self, organization_name: str) -> bool:
        """
        Check whether an organizational unit exists.

        Args:
            organization_name:

        Returns:
            True if organizational unit exists, otherwise False.
        """
        return self.search_organizational_unit(organization_name) is not None

    # =================================================================================
    # Disconnect to ldap
    # =================================================================================
    def disconnect(self) -> None:
        """
        Disconnect an established connection to the LDAP server.

        Raises:
            ActiveDirectoryConnectionError:
                If no connection is established.
        """
        if self.connection:
            self.connection.unbind()
            self.connection = None