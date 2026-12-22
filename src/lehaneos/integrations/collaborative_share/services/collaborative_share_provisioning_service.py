from pathlib import Path

from lehaneos.integrations.iam.exceptions import (
    ActiveDirectoryUserNotFoundError,
    ActiveDirectoryOrganizationUnitNotFoundError,
    ActiveDirectoryUserIncompleteProfileError
)
from lehaneos.integrations.collaborative_share.exceptions import (
    CollaborativeShareGroupAlreadyExistsError,
    CollaborativeShareMemberNotFoundError,
    CollaborativeShareDirectoryAlreadyExistsError,
)
from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.collaborative_share.builders.collaborative_share_builder import CollaborativeShareBuilder
from lehaneos.integrations.collaborative_share.schemas.collaborative_share import CollaborativeShareProvisioning
from lehaneos.settings.settings import settings

class CollaborativeShareProvisioningService:
    """Prepare provisioning data for collaborative file shares.

    Validate Active Directory security groups, the business owner,
    and requested members before constructing the provisioning model.

    Resolve the target directory and organizational unit required
    for the collaborative share.

    This service does not directly create Active Directory groups
    or filesystem resources.
    """
    def __init__(
            self,
            active_directory_client: ActiveDirectoryClient,
            collaborative_share_builder: CollaborativeShareBuilder) -> None:
        """Initialize the collaborative share provisioning service.

        Args:
            active_directory_client: LDAP client used to validate
                Active Directory users, groups, and organizational units.
            collaborative_share_builder: Builder used to generate
                security group names and the target directory path.
        """
        self.active_directory_client = active_directory_client
        self.collaborative_share_builder = collaborative_share_builder


    def provision(self, share_name: str, owner_username: str, members_rw: list[str], members_ro: list[str]) -> CollaborativeShareProvisioning:
        """Build provisioning data for a new collaborative share.

        Validate that the generated security groups do not already exist
        and that the business owner has the required profile attributes.

        Verify the requested members, check the target directory path,
        and resolve the organizational unit where the security groups
        will be created.

        The business owner is automatically included in the read/write
        membership list.

        Args:
            share_name: Name of the collaborative share to provision.
            owner_username: Active Directory username of the business owner.
            members_rw: Usernames to assign read/write access.
            members_ro: Usernames to assign read-only access.

        Returns:
            CollaborativeShareProvisioning: Validated provisioning data
                containing the share identity, business owner, security
                groups, target directory, and initial memberships.

        Raises:
            CollaborativeShareGroupAlreadyExistsError: If either generated
                security group already exists.
            ActiveDirectoryUserNotFoundError: If the business owner
                does not exist.
            ActiveDirectoryUserIncompleteProfileError: If the business
                owner lacks a display name or job title.
            CollaborativeShareMemberNotFoundError: If one or more
                requested members do not exist.
            CollaborativeShareDirectoryAlreadyExistsError: If the
                target directory already exists on the local filesystem.
            ActiveDirectoryOrganizationUnitNotFoundError: If the
                target security group organizational unit does not exist.
            ActiveDirectoryConnectionError: If the LDAP connection
                is unavailable.
            ActiveDirectorySearchError: If an LDAP search fails.
        """
        group_rw_name, group_ro_name , directory_path = self.collaborative_share_builder.build_resources(share_name)

        # ====================================================================
        # Groups RW/RO
        # ====================================================================
        group_rw = self.active_directory_client.search_group(group_rw_name)
        # Check group RW does not exist
        if group_rw is not None:
            raise CollaborativeShareGroupAlreadyExistsError(group_rw_name)

        # Check group RO does not exist
        group_ro = self.active_directory_client.search_group(group_ro_name)
        if group_ro is not None:
            raise CollaborativeShareGroupAlreadyExistsError(group_ro_name)

        # ====================================================================
        # Owner
        # ====================================================================
        owner = self.active_directory_client.search_user(owner_username)
        # Check owner exist in Active Directory.
        missing_attributes = []
        if owner is None:
            raise ActiveDirectoryUserNotFoundError(owner_username)
        if owner.display_name is None:
            missing_attributes.append('display_name')
        if owner.title is None:
            missing_attributes.append('title')
        if missing_attributes:
            raise ActiveDirectoryUserIncompleteProfileError(owner_username, missing_attributes)

        # ====================================================================
        # Members
        # ====================================================================
        invalid_members = []
        members_list_rw = [owner.username]
        for member in members_rw:
            user = self.active_directory_client.search_user(member)
            if user is None:
                invalid_members.append(member)
            else:
                members_list_rw.append(member)

        members_list_ro = []
        for member in members_ro:
            user = self.active_directory_client.search_user(member)
            if user is None:
                invalid_members.append(member)
            else:
                members_list_ro.append(member)

        if invalid_members:
            raise CollaborativeShareMemberNotFoundError(', '.join(invalid_members))

        # ====================================================================
        # Directory Path
        # ====================================================================
        if Path(directory_path).exists():
            raise CollaborativeShareDirectoryAlreadyExistsError(share_name)

        # ====================================================================
        # Directory Path
        # ====================================================================

        organizational_unit = self.active_directory_client.search_organizational_unit(settings.share_cn)
        if organizational_unit is None:
            raise ActiveDirectoryOrganizationUnitNotFoundError(settings.share_cn)

        return CollaborativeShareProvisioning(
            name=share_name.strip(),
            owner_username=owner.username,
            owner_display_name=owner.display_name,
            owner_job=owner.title,
            group_rw=group_rw_name,
            group_ro=group_ro_name,
            directory_path=directory_path,
            groups_ou_dn=organizational_unit.distinguished_name,
            members_rw=members_list_rw,
            members_ro=members_list_ro,
        )