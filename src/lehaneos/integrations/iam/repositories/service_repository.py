from pathlib import Path

from lehaneos.core.persistence.yaml_repository import YamlRepository
from lehaneos.integrations.iam.schemas.service import Service
from lehaneos.settings.settings import settings


class ServiceRepository(YamlRepository):
    """Provide access to service definitions stored in YAML configuration files."""

    PATH_FILE = Path(settings.business_referentials_path / "service.yaml")

    def get_service(self, service_name: str ) -> Service | None:
        """Retrieve a service definition by its configuration identifier.

        Args:
            service_name: Identifier of the service defined
                in the YAML configuration.

        Returns:
            Service | None: The matching service definition,
                or None if no service matches the identifier
                or the configuration data is unavailable.
        """
        data = self._load()

        if data is None:
            return None

        service = data["services"].get(service_name)

        if service is None:
            return None

        return Service.model_validate(service)

    def list_services(self) -> list[Service]:
        """Retrieve all service definitions from the YAML configuration.

        Returns:
            list[Service]: Configured service definitions,
                or an empty list if no configuration data is available.
        """
        data = self._load()

        if data is None:
            return []

        return [
            Service.model_validate(service)
            for service in data["services"].values()
        ]