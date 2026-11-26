from pydantic import BaseModel, Field

class CollaborativeShare(BaseModel):
    """
    represents a Collaborative Share request
    """
    name: str = Field(...,description="Collaborative Share Name")
    owner_username: str = Field(..., description="Active Directory username of the share owner.")
    members_rw: list[str] = Field(default_factory=list, description="Users granted read/write permissions.")
    members_ro: list[str] = Field(default_factory=list, description="Users granted read-only permissions.")

class CollaborativeShareProvisioning(CollaborativeShare):
    """
    Represents a collaborative share provisioning request.
    """
    directory_path: str = Field(..., description="Collaborative share folder path.")
    groups_ou_dn: str = Field(..., description="OU share DN.")
    owner_display_name: str = Field(..., description="Display name of the share owner")
    owner_job: str = Field(..., description="Job title of the share owner")
    group_rw: str = Field(..., description="Read/write Active Directory group")
    group_ro: str = Field(..., description="Read-only Active Directory group")