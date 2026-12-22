from pydantic import BaseModel, Field


class Job(BaseModel):
    """Represent a job definition used for IAM account provisioning.

    Define the organizational placement and security group
    memberships associated with a job.

    Attributes:
        title: Human-readable job title.
        service: Optional identifier of the associated service.
        department: Optional identifier of the associated department.
        organization_unit: Identifier of the target organizational unit.
        groups: Names of the Active Directory groups assigned to the job.
    """
    title: str = Field(..., description="Job title")
    service: str | None = Field(None, description="Associated service identifier")
    department: str | None = Field(None, description="Associated department identifier")
    organization_unit: str = Field(..., description="Target organizational unit identifier")
    groups: list[str] = Field(default_factory=list, description="Active Directory groups assigned to the job")
