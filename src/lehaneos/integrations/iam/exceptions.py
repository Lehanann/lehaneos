from lehaneos.core.exceptions.base import LehaneosTechnicalError, LehaneosBusinessError

# =====================================================================================
# Exceptions based on Technical Exceptions
# =====================================================================================
class ActiveDirectoryConnectionError(LehaneosTechnicalError):
    def __init__(self,) -> None:
        """Raised when a connection to the Active Directory LDAP server fails."""
        super().__init__(
            message="Unable to connect to LDAP Server lehaneos.",
            code="UNABLE_CONNECT_LDAP_SERVER"
        )

class ActiveDirectorySearchError(LehaneosTechnicalError):
    def __init__(self,result_code: int) -> None:
        """Raised when an LDAP search operation fails.

        Attributes:
            result_code: LDAP result code identifying the search failure.
        """
        self.result_code = result_code
        super().__init__(
            message="Unable to complete the LDAP search.",
            code="LDAP_SEARCH_FAILED"
        )
# =====================================================================================
# Exceptions based on Business Exceptions
# =====================================================================================
class ActiveDirectoryError(LehaneosBusinessError):
    """Base exception for Active Directory business rule violations."""
    pass

class ActiveDirectoryUserNotFoundError(ActiveDirectoryError):
    """Raised when the specified Active Directory user does not exist."""
    def __init__(self, user_name: str) -> None:
        self.user_name = user_name
        super().__init__(
            message = f'User "{user_name}" not found.',
            code="USER_NOT_FOUND"
        )

class ActiveDirectoryUserAlreadyExistsError(ActiveDirectoryError):
    """Raised when an Active Directory account already uses the specified username."""
    def __init__(self, user_name: str) -> None:
        self.user_name = user_name
        super().__init__(
            message=f'User "{user_name}" already exists.',
            code="USER_ALREADY_EXISTS"
        )

class ActiveDirectoryUserNotDisabledError(ActiveDirectoryError):
    """Raised when an operation requires a disabled user account."""
    def __init__(self, user_name: str) -> None:
        self.user_name = user_name
        super().__init__(
            message=f'User "{user_name}" is not disabled.',
            code="USER_NOT_DISABLED"
        )

class ActiveDirectoryUserNotInDisabledOUError(ActiveDirectoryError):
    """Raised when a user account is not located in the Disabled organizational unit."""
    def __init__(self, user_name: str) -> None:
        self.user_name = user_name
        super().__init__(
            message=f'User "{user_name}" must be moved to OU=Disabled before deletion.',
            code="USER_NOT_IN_DISABLED_OU"
        )

class ActiveDirectoryUserAlreadyDisabledError(ActiveDirectoryError):
    """Raised when attempting to disable an already disabled user account."""
    def __init__(self, user_name: str) -> None:
        self.user_name = user_name
        super().__init__(
            message=f'User "{user_name}" is already disabled.',
            code="USER_ALREADY_DISABLED"
        )
class ActiveDirectoryUserAlreadyInDisabledOUError(ActiveDirectoryError):
    """Raised when a user account is already located in the Disabled organizational unit."""
    def __init__(self, user_name: str) -> None:
        self.user_name = user_name
        super().__init__(
            message=f'User "{user_name}" is already in OU=Disabled.',
            code="USER_ALREADY_IN_DISABLED_OU"
        )

class ActiveDirectoryGroupNotFoundError(ActiveDirectoryError):
    """Raised when the specified Active Directory security group does not exist."""
    def __init__(self, group_name: str) -> None:
        self.group_name = group_name
        super().__init__(
            message=f'Group "{group_name}" not found.',
            code="GROUP_NOT_FOUND"
        )

class ActiveDirectoryJobNotFoundError(ActiveDirectoryError):
    """Raised when a requested job definition cannot be found."""
    def __init__(self, job_name: str) -> None:
        self.job_name = job_name
        super().__init__(
            message=f'Job "{job_name}" not found.',
            code="JOB_NOT_FOUND"
        )

class ActiveDirectoryCompanyNotFoundError(ActiveDirectoryError):
    """Raised when the company configuration cannot be found."""
    def __init__(self) -> None:
        super().__init__(
            message='Company not found.',
            code="COMPANY_NOT_FOUND"
        )

class ActiveDirectoryOrganizationUnitNotFoundError(ActiveDirectoryError):
    """Raised when the specified organizational unit does not exist."""
    def __init__(self, organization_unit_name: str) -> None:
        self.organization_unit_name = organization_unit_name
        super().__init__(
            message=f'Organization unit "{organization_unit_name}" not found.',
            code="ORGANIZATION_UNIT_NOT_FOUND"
        )

class ActiveDirectoryServiceNotFoundError(ActiveDirectoryError):
    """Raised when a referenced organizational service cannot be found."""
    def __init__(self, job_service_name: str) -> None:
        self.job_service_name = job_service_name
        super().__init__(
            message=f'Service "{job_service_name}" not found.',
            code="SERVICE_NOT_FOUND"
        )

class ActiveDirectoryDepartmentNotFoundError(ActiveDirectoryError):
    """Raised when a referenced department cannot be found."""
    def __init__(self, job_department_name: str) -> None:
        self.job_department_name = job_department_name
        super().__init__(
            message=f'Department "{job_department_name}" not found.',
            code="DEPARTMENT_NOT_FOUND"
        )

class ActiveDirectoryUserIncompleteProfileError(ActiveDirectoryError):
    def __init__(self, user_name: str, missing_attributes: list[str]) -> None:
        """Raised when an Active Directory user lacks required profile attributes.

        Attributes:
            user_name: Username of the affected account.
            missing_attributes: Names of the required attributes that are missing.
        """
        self.user_name = user_name
        self.missing_attributes = missing_attributes
        super().__init__(
            message=f'User "{user_name}" has missing attributes: { ", ".join(missing_attributes)} ',
            code="USER_INCOMPLETE_PROFILE"
        )