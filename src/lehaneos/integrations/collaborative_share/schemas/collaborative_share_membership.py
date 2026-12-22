from pydantic import BaseModel, Field

class CollaborativeShareMembership(BaseModel):
    """Represent a collaborative share membership operation.

    Identify the collaborative share, the associated Active Directory
    security group, and the user whose membership is being managed.

    Attributes:
        share_name: Name of the collaborative share.
        group_name: Name of the associated Active Directory security group.
        username: Active Directory logon name (sAMAccountName) of the user.
    """
    share_name: str = Field(..., title="Collaborative share name")
    group_name: str = Field(..., title="Active Directory security group name")
    username: str = Field(..., title="Active Directory user logon name")