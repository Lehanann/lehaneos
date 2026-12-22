from pydantic import BaseModel, Field

class Department(BaseModel):
    """Represent an organizational department.

    Attributes:
        display_name: Human-readable name of the department.
    """

    display_name: str = Field(..., description="Department display name")