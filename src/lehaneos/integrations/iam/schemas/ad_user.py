from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class ADUser(BaseModel):
    """
    Represents an Active Directory user.
    """

    username: str = Field(..., description="Active directory username")
    email: EmailStr | None = Field(None, description="User email address")
    first_name: str | None = Field(None, description="User first name")
    last_name: str | None = Field(None, description="User last name")
    phone_number: str | None = Field(None, description="User phone number")
    mobile_phone: str | None = Field(None, description="User Mobile phone")
    display_name: str | None = Field(None, description="User display name")
    distinguished_name: str = Field(..., description="User distinguished name")
    parent_ou_dn: str = Field(..., description="Parent OU")
    is_disabled: bool = Field(..., description="Is disabled")
    department: str | None = Field(None, description="User Department")
    account_expires: datetime | None = Field(
        None, description="Account expiration date"
    )
    office: str | None = Field(None, description="User office address")
    user_principal_name: str = Field(..., description="User principal name")
    user_account_control: int = Field(..., description="User account control")
    proxy_addresses: list[str] = Field(
        default_factory=list, description="Email addresses list"
    )
    groups: list[str] = Field(default_factory=list, description="Group names list")
    groups_dn: list[str] = Field(
        default_factory=list, description="Group distinguished names list"
    )
    description: str | None = Field(None, description="User Description")
    title: str | None = Field(None, description="User title")
    company: str | None = Field(None, description="User company")
    street_address: str | None = Field(None, description="User street address")
    city: str | None = Field(None, description="User city")
    country: str | None = Field(None, description="User country")
