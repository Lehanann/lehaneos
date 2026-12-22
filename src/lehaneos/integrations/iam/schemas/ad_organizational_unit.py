from datetime import datetime

from pydantic import BaseModel, Field


class ADOrganizationalUnit(BaseModel):
    """Represent an Active Directory organizational unit.

    Attributes:
        distinguished_name: Distinguished name identifying the
            organizational unit.
        organizational_unit_name: Name of the organizational unit.
        created_at: Date and time when the organizational unit
            was created.
        updated_at: Date and time when the organizational unit
            was last modified.
    """
    distinguished_name: str = Field(..., description="Distinguished name of organizational unit")
    organizational_unit_name: str = Field(..., description="Organizational unit name")
    created_at: datetime | None = Field(None, description="Organizational unit creation timestamp")
    updated_at: datetime | None = Field(None, description="Organizational unit last modification timestamp")