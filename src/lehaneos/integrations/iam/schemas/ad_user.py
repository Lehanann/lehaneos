from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class ADUser(BaseModel):
    """Represent an Active Directory user and their account information.

    Attributes:
        username: Active Directory logon name (sAMAccountName).
        email: Primary email address of the user.
        first_name: User's given name.
        last_name: User's surname.
        phone_number: User's telephone number.
        mobile_phone: User's mobile telephone number.
        display_name: User's display name.
        distinguished_name: Distinguished name identifying the account.
        parent_ou_dn: Distinguished name of the parent container or
            organizational unit.
        is_disabled: Whether the account is disabled.
        department: Department associated with the user.
        account_expires: Account expiration timestamp, or None
            if no expiration date is available.
        office: Office location associated with the user.
        user_principal_name: User Principal Name (UPN).
        user_account_control: Active Directory account control flags.
        proxy_addresses: Email proxy addresses associated with the account.
        groups: Common names extracted from direct group memberships.
        groups_dn: Distinguished names of directly assigned groups.
        description: Optional description of the account.
        title: User's job title.
        company: Company associated with the user.
        street_address: User's street address.
        city: User's city.
        country: User's country.
    """
    username: str = Field(..., description="Active Directory logon name")
    email: EmailStr | None = Field(None, description="User email address")
    first_name: str | None = Field(None, description="User first name")
    last_name: str | None = Field(None, description="User last name")
    phone_number: str | None = Field(None, description="User phone number")
    mobile_phone: str | None = Field(None, description="User mobile phone number")
    display_name: str | None = Field(None, description="User display name")
    distinguished_name: str = Field(..., description="User distinguished name")
    parent_ou_dn: str = Field(..., description="Distinguished name of the parent organizational unit")
    is_disabled: bool = Field(..., description="Whether the account is disabled")
    department: str | None = Field(None, description="User department")
    account_expires: datetime | None = Field(
        None, description="Account expiration timestamp, or None if the account never expires"
    )
    office: str | None = Field(None, description="User office location")
    user_principal_name: str = Field(..., description="User principal name")
    user_account_control: int = Field(..., description="Active Directory account control flags")
    proxy_addresses: list[str] = Field(
        default_factory=list, description="Email proxy addresses"
    )
    groups: list[str] = Field(default_factory=list, description="Common names of directly assigned groups")
    groups_dn: list[str] = Field(
        default_factory=list, description="Distinguished names of directly assigned groups"
    )
    description: str | None = Field(None, description="User description")
    title: str | None = Field(None, description="User title")
    company: str | None = Field(None, description="User company")
    street_address: str | None = Field(None, description="User street address")
    city: str | None = Field(None, description="User city")
    country: str | None = Field(None, description="User country")
