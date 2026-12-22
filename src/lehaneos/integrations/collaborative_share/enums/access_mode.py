from enum import StrEnum

class CollaborativeShareAccessMode(StrEnum):
    """Define access modes for collaborative share memberships.

    Attributes:
        RO: Read-only access to the collaborative share.
        RW: Read and write access to the collaborative share.
    """
    RO = "RO"
    RW = "RW"