from pydantic import BaseModel, Field

class CollaborativeShare(BaseModel):
    """Represent a collaborative share creation request.

    Define the share name, business owner, and initial members
    assigned to read/write and read-only access groups.

    Attributes:
        name: Name of the collaborative share.
        owner_username: Active Directory username of the business owner.
        members_rw: Usernames granted read/write access.
        members_ro: Usernames granted read-only access.
    """
    name: str = Field(...,description="Collaborative share name")
    owner_username: str = Field(..., description="Active Directory username of the business owner")
    members_rw: list[str] = Field(default_factory=list, description="Usernames granted read/write access")
    members_ro: list[str] = Field(default_factory=list, description="Usernames granted read-only access")

class CollaborativeShareProvisioning(CollaborativeShare):
    """Represent the data required to provision a collaborative share.

    Extend the initial share request with the target directory,
    Active Directory group location, business owner information,
    and generated security group names.

    Attributes:
        directory_path: Filesystem path of the collaborative share directory.
        groups_ou_dn: Distinguished name of the organizational unit
            where the security groups will be created.
        owner_display_name: Display name of the share's business owner.
        owner_job: Job title of the share's business owner.
        group_rw: Name of the read/write security group.
        group_ro: Name of the read-only security group.
    """
    directory_path: str = Field(..., description="Collaborative share directory path")
    groups_ou_dn: str = Field(..., description="Distinguished name of the security groups organizational unit")
    owner_display_name: str = Field(..., description="Business owner display name")
    owner_job: str = Field(..., description="Business owner job title")
    group_rw: str = Field(..., description="Read/write security group name")
    group_ro: str = Field(..., description="Read-only security group name")