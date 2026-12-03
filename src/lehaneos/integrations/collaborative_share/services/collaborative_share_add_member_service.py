import logging

from lehaneos.integrations.collaborative_share.enums.access_mode import CollaborativeShareAccessMode

from lehaneos.integrations.active_directory.exceptions import (
    ActiveDirectoryUserNotFoundError,
    ActiveDirectoryGroupNotFoundError
)

from lehaneos.integrations.collaborative_share.exceptions import (
    CollaborativeShareAccessModeError
)

from lehaneos.integrations.active_directory.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.collaborative_share.builders.collaborative_share_builder import CollaborativeShareBuilder
from lehaneos.integrations.collaborative_share.schemas.collaborative_share_membership import CollaborativeShareMembership


logger = logging.getLogger(__name__)

class CollaborativeShareAddMemberService:

    def __init__(
            self,
            active_directory_client: ActiveDirectoryClient,
            collaborative_share_builder: CollaborativeShareBuilder
    ) -> None:
        self.active_directory_client = active_directory_client
        self.collaborative_share_builder = collaborative_share_builder

    def add_member(
            self,
            share_name: str,
            username: str,
            access_mode: CollaborativeShareAccessMode
    ) -> CollaborativeShareMembership:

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
        if not self.active_directory_client.user_exists(username):
            logger.warning(
                "User %s does not exist",
                username
            )
            raise ActiveDirectoryUserNotFoundError(f"User {username} does not exist")


    def _ensure_groups_exist(
            self,
            *group_names: str
    ) -> None:
        for group_name in group_names:
            if not self.active_directory_client.group_exists(group_name):
                logger.warning(
                    "Group %s does not exist",
                    group_name
                )
                raise ActiveDirectoryGroupNotFoundError(
                    f"Group'{group_name} does not exist")

    @staticmethod
    def _resolve_group(
        access_mode: CollaborativeShareAccessMode,
        group_rw: str,
        group_ro: str
    ) -> str:

        match access_mode:
            case CollaborativeShareAccessMode.RW:
                return group_rw
            case CollaborativeShareAccessMode.RO:
                return group_ro
            case _:
                raise CollaborativeShareAccessModeError(
                    f"Unsupported access mode '{access_mode!r}'"
                )