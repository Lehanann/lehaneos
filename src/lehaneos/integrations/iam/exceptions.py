from lehaneos.core.exceptions.base import LehaneosTechnicalError, LehaneosBusinessError

# =====================================================================================
# Exceptions based on Technical Exceptions
# =====================================================================================
class ActiveDirectoryConnectionError(LehaneosTechnicalError):
    def __init__(self,):
        super().__init__(
            message="Unable to connect to LDAP Server lehaneos.",
            code="UNABLE_CONNECT_LDAP_SERVER"
        )

class ActiveDirectorySearchError(LehaneosTechnicalError):
    def __init__(self,result_code: int):
        self.result_code = result_code

        super().__init__(
            message="Unable to complete the LDAP search.",
            code="LDAP_SEARCH_FAILED"
        )
# =====================================================================================
# Exceptions based on Business Exceptions
# =====================================================================================
class ActiveDirectoryError(LehaneosBusinessError):
    pass

class ActiveDirectoryUserNotFoundError(ActiveDirectoryError):
    def __init__(self, user_name: str):
        self.user_name = user_name
        super().__init__(
            message = f'User "{user_name}" not found.',
            code="USER_NOT_FOUND"
        )

class ActiveDirectoryUserAlreadyExistsError(ActiveDirectoryError):
    def __init__(self, user_name: str):
        self.user_name = user_name
        super().__init__(
            message=f'User "{user_name}" already exists.',
            code="USER_ALREADY_EXISTS"
        )

class ActiveDirectoryUserNotDisabledError(ActiveDirectoryError):
    def __init__(self, user_name: str):
        self.user_name = user_name
        super().__init__(
            message=f'User "{user_name}" is not disabled.',
            code="USER_NOT_DISABLED"
        )

class ActiveDirectoryUserNotInDisabledOUError(ActiveDirectoryError):
    def __init__(self, user_name: str):
        self.user_name = user_name
        super().__init__(
            message=f'User "{user_name}" must be moved to OU=Disabled before deletion.',
            code="USER_NOT_IN_DISABLED_OU"
        )

class ActiveDirectoryUserAlreadyDisabledError(ActiveDirectoryError):
    def __init__(self, user_name: str):
        self.user_name = user_name
        super().__init__(
            message=f'User "{user_name}" is already disabled.',
            code="USER_ALREADY_DISABLED"
        )
class ActiveDirectoryUserAlreadyInDisabledOUError(ActiveDirectoryError):
    def __init__(self, user_name: str):
        self.user_name = user_name
        super().__init__(
            message=f'User "{user_name}" is already in OU=Disabled.',
            code="USER_ALREADY_IN_DISABLED_OU"
        )

class ActiveDirectoryGroupNotFoundError(ActiveDirectoryError):
    def __init__(self, group_name: str):
        self.group_name = group_name
        super().__init__(
            message=f'Group "{group_name}" not found.',
            code="GROUP_NOT_FOUND"
        )

class ActiveDirectoryJobNotFoundError(ActiveDirectoryError):
    def __init__(self, job_name: str):
        self.job_name = job_name
        super().__init__(
            message=f'Job "{job_name}" not found.',
            code="JOB_NOT_FOUND"
        )

class ActiveDirectoryCompanyNotFoundError(ActiveDirectoryError):
    def __init__(self):
        super().__init__(
            message=f'Company not found.',
            code="COMPANY_NOT_FOUND"
        )

class ActiveDirectoryOrganizationUnitNotFoundError(ActiveDirectoryError):
    def __init__(self, organization_unit_name: str):
        self.organization_unit_name = organization_unit_name
        super().__init__(
            message=f'Organization unit "{organization_unit_name}" not found.',
            code="ORGANIZATION_UNIT_NOT_FOUND"
        )

class ActiveDirectoryServiceNotFoundError(ActiveDirectoryError):
    def __init__(self, job_service_name: str):
        self.job_service_name = job_service_name
        super().__init__(
            message=f'Service "{job_service_name}" not found.',
            code="SERVICE_NOT_FOUND"
        )

class ActiveDirectoryDepartmentNotFoundError(ActiveDirectoryError):
    def __init__(self, job_department_name: str):
        self.job_department_name = job_department_name
        super().__init__(
            message=f'Department "{job_department_name}" not found.',
            code="DEPARTMENT_NOT_FOUND"
        )

class ActiveDirectoryUserIncompleteProfileError(ActiveDirectoryError):
    def __init__(self, user_name: str, missing_attributes: list[str]):
        self.user_name = user_name
        self.missing_attributes = missing_attributes
        super().__init__(
            message=f'User {user_name} has missing attributes: { ", ".join(missing_attributes)} ',
            code="USER_INCOMPLETE_PROFILE"
        )