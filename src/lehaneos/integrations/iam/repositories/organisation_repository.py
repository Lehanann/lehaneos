from pathlib import Path

from lehaneos.core.persistence.yaml_repository import YamlRepository
from lehaneos.integrations.iam.schemas.company import Company
from lehaneos.integrations.iam.schemas.department import Department
from lehaneos.integrations.iam.schemas.organization import (
    OrganizationUnit,
)
from lehaneos.settings.settings import settings


class OrganizationRepository(YamlRepository):
    """Provide access to organizational reference data stored in YAML.

    Retrieve company information, departments, and organizational
    units from the organization configuration file.
    """

    PATH_FILE = Path( settings.business_referentials_path / "organization.yaml")

    def get_company(self) -> Company | None:
        """Retrieve company information from the organization configuration.

        Returns:
            Company | None: The configured company information,
                or None if no configuration data is available.
        """
        data = self._load()

        if data is None:
            return None

        return Company.model_validate(data["company"])

    def get_department(self, department_name: str) -> Department | None:
        """Retrieve a department by its configuration identifier.

        Args:
            department_name: Identifier of the department defined
                in the organization configuration.

        Returns:
            Department | None: The matching department, or None
                if no department matches the identifier or the
                configuration data is unavailable.
        """
        data = self._load()

        if data is None:
            return None

        department = data["departments"].get(department_name)
        if department is None:
            return None

        return Department.model_validate(department)

    def get_organization_unit(self, name_unit: str) -> OrganizationUnit | None:
        """Retrieve an organizational unit by its configuration identifier.

        Args:
            name_unit: Identifier of the organizational unit defined
                in the organization configuration.

        Returns:
            OrganizationUnit | None: The matching organizational unit,
                or None if no matching entry exists or the configuration
                data is unavailable.
        """
        data = self._load()
        if data is None:
            return None

        organization_unit = data["organization_units"].get(name_unit)
        if organization_unit is None:
            return None

        return OrganizationUnit.model_validate(organization_unit)

    def list_organization_units(self) -> list[OrganizationUnit]:
        """Retrieve all organizational units from the YAML configuration.

        Returns:
            list[OrganizationUnit]: Configured organizational units,
                or an empty list if no configuration data is available.
        """
        data = self._load()

        if data is None:
            return []
        return [
            OrganizationUnit.model_validate(unit)
            for unit in data["organization_units"].values()
        ]

