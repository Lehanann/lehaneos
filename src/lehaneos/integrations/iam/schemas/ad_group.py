from datetime import datetime

from pydantic import BaseModel, Field


class ADGroup(BaseModel):
    """Represent an Active Directory group and its membership information.

    Attributes:
        name: Common name of the Active Directory group.
        distinguished_name: Distinguished name identifying the group.
        members_dn: Distinguished names of the group's direct members.
        members: Common names extracted from the distinguished names of the group's direct members.
        description: Optional description of the group.
        created_at: Date and time when the group was created.
        updated_at: Date and time when the group was last modified.
    """
    name: str = Field(..., description="Active directory group name")
    distinguished_name: str = Field(..., description="Group distinguished name")
    members_dn: list[str] = Field(default_factory=list, description="Distinguished names of the group members")
    members: list[str] = Field(default_factory=list, description="Names of the group members")
    description: str | None = Field(None, description="Group description")
    created_at: datetime | None = Field(None, description="Group creation timestamp")
    updated_at: datetime | None = Field(None, description="Group last modification timestamp")
