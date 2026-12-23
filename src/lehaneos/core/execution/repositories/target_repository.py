from pathlib import Path

from lehaneos.settings.settings import settings
from lehaneos.core.persistence.yaml_repository import YamlRepository
from lehaneos.core.execution.schemas.execution_target import ExecutionTarget

class ExecutionTargetRepository(YamlRepository):
    """Provide access to execution targets defined in YAML configuration.

    Load target definitions from the infrastructure referential
    and convert them into validated ExecutionTarget models.
    """
    PATH_FILE = Path(settings.infrastructure_referentials_path / "targets.yaml")

    def get_execution_target(self, target_name: str) -> ExecutionTarget | None:
        """Retrieve an execution target by its configuration identifier.

        Load the infrastructure target definitions and retrieve the
        entry matching the specified identifier.

        Include the target identifier in the data used to construct
        the ExecutionTarget model.

        Args:
            target_name: Identifier of the target defined
                in the YAML configuration.

        Returns:
            ExecutionTarget | None: Validated execution target,
                or None if the target does not exist or the
                configuration data is unavailable.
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
