import logging

from lehaneos.core.execution.exceptions import ExecutionActionNotFoundError, ExecutionTargetNotFoundError
from lehaneos.core.execution.repositories.target_repository import ExecutionTargetRepository
from lehaneos.core.execution.repositories.action_repository import ExecutionActionRepository
from lehaneos.core.execution.schemas.execution_plan import ExecutionPlan

logger = logging.getLogger(__name__)

class ExecutionService:

    def __init__(self, target_repository: ExecutionTargetRepository,action_repository: ExecutionActionRepository):
        self.target_repository = target_repository
        self.action_repository = action_repository

    def get_execution_plan(self, action_name: str) -> ExecutionPlan:

        action = self.action_repository.get_execution_action(action_name)

        if action is None:
            logger.error(
                "Action %s not found.",
                action_name
            )
            raise ExecutionActionNotFoundError("Action not found.")

        target = self.target_repository.get_execution_target(action.target)

        if target is None:
            logger.error(
                "Target '%s' referenced by action '%s' not found.",
                action.target,
                action_name
            )
            raise ExecutionTargetNotFoundError("Target not found.")

        execution_plan = ExecutionPlan(
            action_name=action.name,
            target_identifier=target.identifier,
            target_name=target.name,
            host=target.host,
            platform=target.platform,
            transport=target.transport,
            runner=action.runner,
            script=action.script,
        )
        return execution_plan