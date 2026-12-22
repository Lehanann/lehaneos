from pydantic import BaseModel, Field


class UserIdentityBase(BaseModel):
    """Represent the minimal identity information of an Active Directory user.

    Attributes:
        username: Active Directory logon name (sAMAccountName).
        display_name: Optional display name of the user.
    """
    username: str = Field(..., description="Active Directory logon name")
    display_name: str | None = Field(None, description="User display name")

class UserIdentity(UserIdentityBase):
    """Represent an Active Directory user identity with its distinguished name.

    Extend the base user identity with the distinguished name
    required to identify the account in Active Directory.

    Attributes:
        distinguished_name: Distinguished name identifying the user account.
    """
    distinguished_name: str = Field(..., description="User distinguished name")


class UserMove(UserIdentity):
    """Represent the data required to move an Active Directory user.

    Extend the user identity with the destination organizational
    unit used during account enablement or disablement.

    Attributes:
        target_ou_dn: Distinguished name of the destination
            organizational unit.
    """
    target_ou_dn: str = Field(..., description="Distinguished name of the target organizational unit")

class UserResetPassword(UserIdentityBase):
    """Represent the data required to reset an Active Directory user password.

    Extend the base user identity with the newly generated
    temporary password required for the reset operation.

    This model contains sensitive authentication data and must
    not be logged or exposed to unauthorized consumers.

    Attributes:
        new_password: Temporary password generated for the user account.
    """
    new_password: str = Field(..., description="New temporary account password (sensitive)")