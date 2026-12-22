from lehaneos.core.exceptions.base import LehaneosBusinessError

# =====================================================================================
# Exceptions based on Business Exceptions
# =====================================================================================

class CollaborativeShareError(LehaneosBusinessError):
    """Base exception for collaborative share business rule violations."""
    pass

class CollaborativeShareMemberNotFoundError(CollaborativeShareError):
    """Raised when requested collaborative share members cannot be found."""

    def __init__(self, members: str) -> None:
        """Initialize the missing-members exception.

        Args:
            members: Name or comma-separated names of the missing members.
        """
        self.members = members
        super().__init__(
            message=f'Members "{members}" not found.',
            code="MEMBERS_NOT_FOUND"
        )

class CollaborativeShareGroupAlreadyExistsError(CollaborativeShareError):
    """Raised when a security group required for a new share already exists."""

    def __init__(self, group_name: str) -> None:
        """Initialize the existing-group exception.

        Args:
            group_name: Name of the existing Active Directory security group.
        """
        self.group_name = group_name
        super().__init__(
            message=f'Group name "{group_name}" already exists.',
            code="GROUP_ALREADY_EXISTS"
        )

class CollaborativeShareDirectoryAlreadyExistsError(CollaborativeShareError):
    """Raised when the target directory for a collaborative share already exists."""

    def __init__(self, share_name: str) -> None:
        """Initialize the existing-directory exception.

        Args:
            share_name: Name of the collaborative share being provisioned.
        """
        self.share_name = share_name
        super().__init__(
            message=f'Share "{share_name}" already exists.',
            code="SHARE_ALREADY_EXISTS"
        )

class CollaborativeShareGroupNotFoundError(CollaborativeShareError):
    """Raised when a required collaborative share security group does not exist."""

    def __init__(self, group_name: str) -> None:
        """Initialize the missing-group exception.

        Args:
            group_name: Name of the missing Active Directory security group.
        """
        self.group_name = group_name
        super().__init__(
            message=f'Group "{group_name}" not found.',
            code="GROUP_NOT_FOUND"
        )

class CollaborativeShareAccessModeError(CollaborativeShareError):
    """Raised when an unsupported collaborative share access mode is requested."""

    def __init__(self, access_mode: str) -> None:
        """Initialize the unsupported-access-mode exception.

        Args:
            access_mode: Unsupported access mode provided for the operation.
        """
        self.access_mode = access_mode
        super().__init__(
            message=f'Unsupported access mode "{access_mode}".',
            code="UNSUPPORTED_ACCESS_MODE"
        )