from lehaneos.core.exceptions.base import LehaneosError

class CollaborativeShareAlreadyExistsError(LehaneosError):
    pass

class CollaborativeShareOwnerNotFoundError(LehaneosError):
    pass

class CollaborativeShareMemberNotFoundError(LehaneosError):
    pass

class CollaborativeShareGroupAlreadyExistsError(LehaneosError):
    pass

class CollaborativeShareDirectoryAlreadyExistsError(LehaneosError):
    pass