from pathlib import Path

from lehaneos.integrations.active_directory.exceptions import (
    ActiveDirectoryUserNotFoundError,
    ActiveDirectoryOrganizationUnitNotFoundError,
    ActiveDirectoryUserIncompleteProfileError
)
from lehaneos.integrations.collaborative_share.exceptions import (
    CollaborativeShareGroupAlreadyExistsError,
    CollaborativeShareMemberNotFoundError,
    CollaborativeShareDirectoryAlreadyExistsError,
)
from lehaneos.integrations.active_directory.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.collaborative_share.builders.collaborative_share_builder import CollaborativeShareBuilder
from lehaneos.integrations.collaborative_share.schemas.collaborative_share import CollaborativeShareProvisioning
from lehaneos.settings.settings import settings

class CollaborativeShareProvisioningService:
    def __init__(
            self,
            active_directory_client: ActiveDirectoryClient,
            collaborative_share_builder: CollaborativeShareBuilder):
        self.active_directory_client = active_directory_client
        self.collaborative_share_builder = collaborative_share_builder


    def provision(self, share_name: str, owner_username: str, members_rw: list[str], members_ro: list[str]) -> CollaborativeShareProvisioning:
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