from pydantic import BaseModel, Field


class OrganizationUnit(BaseModel):
    """Represent an organizational unit defined in IAM reference data.

    Store the display name and Active Directory organizational unit
    name used during account provisioning.

    Attributes:
        display_name: Human-readable name of the organizational unit.
        ou_name: Active Directory organizational unit name.
    """

    display_name: str = Field(..., description="Organizational unit display name")
    ou_name: str = Field(..., description="Active Directory organizational unit name")
