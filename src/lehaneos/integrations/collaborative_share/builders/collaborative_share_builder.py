from lehaneos.settings.settings import settings
from lehaneos.core.sanitizers.string_sanitizer import StringSanitizer

class CollaborativeShareBuilder:

    def build_resources(
        self,
        share_name: str
    ) -> tuple[str, str, str]:
        """
         Generate collaborative share resources.

         Args:
             share_name: Collaborative share name.

         Returns:
             A tuple containing the generated read/write group,
             read-only group and collaborative share directory path.
         """
        normalized_name = StringSanitizer.to_identifier(share_name)

        group_rw = f"GRP_{normalized_name}_RW"
        group_ro = f"GRP_{normalized_name}_RO"

        directory_path = f"{settings.share_root_path}\\{normalized_name}"

        return group_rw, group_ro, directory_path