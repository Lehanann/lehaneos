from pydantic import BaseModel, Field

class Service(BaseModel):
    """Represent an organizational service defined in IAM reference data.

    Attributes:
        display_name: Human-readable name of the service.
        department: Identifier of the department associated with the service.
    """
    display_name: str = Field(..., description="Service display name")
    department: str = Field(..., description="Associated department identifier")