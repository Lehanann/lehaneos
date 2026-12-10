from lehaneos.core.exceptions.base import LehaneosBusinessError

# =====================================================================================
# Exceptions based on Business Exceptions
# =====================================================================================

class CollaborativeShareError(LehaneosBusinessError):
    pass

class CollaborativeShareMemberNotFoundError(CollaborativeShareError):
    def __init__(self, members: str):
        self.members = members
        super().__init__(
            message=f'Members "{members}" not found.',
            code="MEMBERS_NOT_FOUND"
        )

class CollaborativeShareGroupAlreadyExistsError(CollaborativeShareError):
    def __init__(self, group_name: str):
        self.group_name = group_name
        super().__init__(
            message=f'Group name "{group_name}" already exists.',
            code="GROUP_ALREADY_EXISTS"
        )

class CollaborativeShareDirectoryAlreadyExistsError(CollaborativeShareError):
    def __init__(self, share_name: str):
        self.share_name = share_name
        super().__init__(
            message=f'Share "{share_name}" already exists.',
            code="SHARE_ALREADY_EXISTS"
        )

class CollaborativeShareGroupNotFoundError(CollaborativeShareError):
    def __init__(self, group_name: str):
        self.group_name = group_name
        super().__init__(
            message=f'Group "{group_name}" not found.',
            code="GROUP_NOT_FOUND"
        )

class CollaborativeShareAccessModeError(CollaborativeShareError):
    def __init__(self, access_mode: str):
        self.access_mode = access_mode
        super().__init__(
            message=f'Unsupported access mode "{access_mode}".',
            code="UNSUPPORTED_ACCESS_MODE"
        )