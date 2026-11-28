from pathlib import Path

from lehaneos.settings.settings import settings
from lehaneos.core.persistence.yaml_repository import YamlRepository
from lehaneos.core.execution.schemas.execution_action import ExecutionAction

class ExecutionActionRepository(YamlRepository):

    PATH_FILE: Path = Path(settings.infrastructure_referentials_path / "actions.yaml")

    def get_execution_action(self, action_name: str) -> ExecutionAction | None:
        """
        Retrieve an action definition by its identifier.

        Args:
            action_name: Action identifier defined in the actions configuration file.

        Returns:
            The matching ExecutionAction instance if found, otherwise None.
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