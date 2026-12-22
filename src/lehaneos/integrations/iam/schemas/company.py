from pydantic import BaseModel, Field


class Company(BaseModel):
    """Represent company information used for IAM account provisioning.

    Attributes:
        name: Name of the company.
        street: Street address of the company.
        city: City where the company is located.
        country: Country where the company is located.
        domain: Active Directory domain used to generate user principal names.
        email_domain: Email domain used to generate user email addresses.
    """
    name: str = Field(..., description="Company name")
    street: str = Field(..., description="Company street address")
    city: str = Field(..., description="Company city")
    country: str = Field(..., description="Company country")
    domain: str = Field(..., description="Active Directory domain for user principal names")
    email_domain: str = Field(..., description="Domain used for company email addresses")
