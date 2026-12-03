import logging

from lehaneos.integrations.active_directory.exceptions import (
    ActiveDirectoryUserNotFoundError,
    ActiveDirectoryGroupNotFoundError
)

from lehaneos.integrations.collaborative_share.exceptions import CollaborativeShareMemberNotFoundError
from lehaneos.integrations.active_directory.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.collaborative_share.builders.collaborative_share_builder import CollaborativeShareBuilder
from lehaneos.integrations.collaborative_share.schemas.collaborative_share_membership import CollaborativeShareMembership


logger = logging.getLogger(__name__)

class CollaborativeShareRemoveMemberService:

    def __init__(self, active_directory_client: ActiveDirectoryClient, collaborative_share_builder: CollaborativeShareBuilder):
        self.active_directory_client = active_directory_client
        self.collaborative_share_builder = collaborative_share_builder

    def remove_member(self, share_name: str, username: str ) -> CollaborativeShareMembership:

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
            logger.error(
                "User %s is not member of any group",
                username
            )
            raise CollaborativeShareMemberNotFoundError("User is not member of any group")

    def _ensure_user_exists(self, username: str) -> None:
        if not self.active_directory_client.user_exists(username):
            logger.error(
                "User %s does not exist",
                username
            )
            raise ActiveDirectoryUserNotFoundError(f"User {username} does not exist")

    def _ensure_groups_exist(self, *group_names: str) -> None:
        for group_name in group_names:
            if not self.active_directory_client.group_exists(group_name):
                logger.error(
                    "Group %s does not exist",
                    group_name
                )
                raise ActiveDirectoryGroupNotFoundError(f"Group {group_name} does not exist")
