from lehaneos.settings.settings import settings
from lehaneos.core.sanitizers.string_sanitizer import StringSanitizer

class CollaborativeShareBuilder:
    """Build resource identifiers for collaborative file shares.

    Generate Active Directory group names and filesystem paths
    from normalized collaborative share names.
    """
    def build_resources(
        self,
        share_name: str
    ) -> tuple[str, str, str]:
        """Generate group names and a directory path for a collaborative share.

        Normalize the provided share name and construct the corresponding
        read/write group, read-only group, and target directory path.

        Args:
            share_name: Name of the collaborative share to provision.

        Returns:
            tuple[str, str, str]: Generated read/write group name,
                read-only group name, and target directory path,
                in that order.
        """
        normalized_name = StringSanitizer.to_identifier(share_name)

        group_rw = f"GRP_SHARE_{normalized_name}_RW"
        group_ro = f"GRP_SHARE_{normalized_name}_RO"

        directory_path = f"{settings.share_root_path}\\{normalized_name}"

        return group_rw, group_ro, directory_path