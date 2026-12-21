from lehaneos.core.security.password_generator import PasswordGenerator

from lehaneos.integrations.iam.exceptions import (
    ActiveDirectoryUserNotFoundError
)
from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.iam.schemas.user_identity import UserResetPassword

class UserResetPasswordService:
    """Prepare password reset data for an Active Directory user.

    Validate the target account and generate a new temporary password
    before constructing the password reset payload.

    This service does not modify the account password in Active Directory.
    """

    def __init__(self, active_directory_client: ActiveDirectoryClient):
        """Initialize the user password reset service.

        Args:
            active_directory_client: LDAP client used to retrieve
                and validate Active Directory user information.
        """
        self.active_directory_client = active_directory_client


    def reset_password(self, username: str) -> UserResetPassword:
        """Build password reset data for an Active Directory user.

        Verify that the specified account exists and generate a new
        temporary password for the password reset operation.

        Args:
            username: Active Directory logon name (sAMAccountName)
                of the account whose password must be reset.

        Returns:
            UserResetPassword: User identity information and the
                newly generated temporary password.

        Raises:
            ActiveDirectoryUserNotFoundError: If the specified user
                does not exist in Active Directory.
            ActiveDirectoryConnectionError: If the LDAP connection
                is unavailable.
            ActiveDirectorySearchError: If an LDAP search fails.
        """
        # ======================================================
        # User Identity
        # ======================================================
        # get username on the active directory
        user = self.active_directory_client.search_user(username)
        # Check username if not exists causes an error
        if user is None:
            raise ActiveDirectoryUserNotFoundError(username)

        return UserResetPassword(
            username=user.username,
            display_name=user.display_name,
            new_password=PasswordGenerator.generate()
        )