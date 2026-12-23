from pathlib import Path

from lehaneos.settings.settings import settings
from lehaneos.core.persistence.yaml_repository import YamlRepository
from lehaneos.core.execution.schemas.execution_action import ExecutionAction

class ExecutionActionRepository(YamlRepository):
    """Provide access to execution actions defined in YAML configuration.

    Load action definitions from the infrastructure referential
    and convert them into validated ExecutionAction models.
    """
    PATH_FILE: Path = Path(settings.infrastructure_referentials_path / "actions.yaml")

    def get_execution_action(self, action_name: str) -> ExecutionAction | None:
        """Retrieve an execution action by its configuration identifier.

        Load the infrastructure action definitions and retrieve the
        entry matching the specified identifier.

        Include the action identifier in the data used to construct
        the ExecutionAction model.

        Args:
            action_name: Identifier of the action defined
                in the YAML configuration.

        Returns:
            ExecutionAction | None: Validated execution action,
                or None if the action does not exist or the
                configuration data is unavailable.
        """
        data = self._load()
        if data is None:
            return None

        execution_action = data["actions"].get(action_name)

        if execution_action is None:
            return None

        return ExecutionAction.model_validate(
            {
                "name": action_name,
                **execution_action
            }
        )