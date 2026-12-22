from pydantic import BaseModel, EmailStr, Field


class UserAccountProvisioning(BaseModel):
    """Represent the data required to provision an Active Directory user.

    Store the validated identity, organizational information,
    group memberships, and temporary credentials needed to
    prepare a new Active Directory account.

    This model contains sensitive authentication data and must
    not be logged or exposed to unauthorized consumers.

    Attributes:
        username: Active Directory logon name (sAMAccountName).
        email: Primary email address of the user.
        first_name: User's given name.
        last_name: User's surname.
        display_name: User's display name.
        organization_unit_dn: Distinguished name of the target
            organizational unit.
        temporary_password: Temporary password generated for
            the new account.
        user_principal_name: Active Directory User Principal Name (UPN).
        proxy_addresses: Email proxy addresses associated with the account.
        groups_dn: Distinguished names of the groups assigned to the account.
        title: User's job title.
        service_name: Optional name of the associated organizational service.
        department_name: Optional name of the associated department.
        company: Name of the company.
        street_address: User's street address.
        city: User's city.
        country: User's country.
    """
    username: str = Field(..., description="Active Directory logon name")
    email: EmailStr = Field(..., description="User email address")
    first_name: str = Field(..., description="User first name")
    last_name: str = Field(..., description="User last name")
    display_name: str = Field(..., description="User display name")
    organization_unit_dn: str = Field(
        ..., description="Distinguished name of the target organizational unit"
    )
    temporary_password: str = Field(..., description="Temporary account password (sensitive)")
    user_principal_name: str = Field(..., description="	Active Directory User Principal Name")
    proxy_addresses: list[str] = Field(
        default_factory=list, description="	Email proxy addresses"
    )
    groups_dn: list[str] = Field(
        default_factory=list, description="Distinguished names of assigned groups"
    )
    title: str = Field(..., description="User job title")
    service_name: str | None = Field(None, description="Associated organizational service name")
    department_name: str | None = Field(None, description="Associated department name")
    company: str = Field(..., description="User company")
    street_address: str = Field(..., description="User street address")
    city: str = Field(..., description="User city")
    country: str = Field(..., description="User country")
