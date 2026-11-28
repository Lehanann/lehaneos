from pathlib import Path

from lehaneos.settings.settings import settings
from lehaneos.core.persistence.yaml_repository import YamlRepository
from lehaneos.core.execution.schemas.execution_target import ExecutionTarget

class ExecutionTargetRepository(YamlRepository):
    PATH_FILE = Path(settings.infrastructure_referentials_path / "targets.yaml")

    def get_execution_target(self, target_name: str) -> ExecutionTarget | None:
        """
        Retrieve a target definition by its identifier.

        Args:
            target_name: Target identifier defined in the targets configuration file.

        Returns:
            The matching ExecutionTarget instance if found, otherwise None.
        """
        data = self._load()

        if data is None:
            return None

        execution_target = data["targets"].get(target_name)
        if execution_target is None:
            return None

        return ExecutionTarget.model_validate(
            {
                "identifier": target_name,
                **execution_target
            }
        )
