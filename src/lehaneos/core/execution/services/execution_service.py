from lehaneos.core.execution.exceptions import ExecutionActionNotFoundError, ExecutionTargetNotFoundError
from lehaneos.core.execution.repositories.target_repository import ExecutionTargetRepository
from lehaneos.core.execution.repositories.action_repository import ExecutionActionRepository
from lehaneos.core.execution.schemas.execution_plan import ExecutionPlan


class ExecutionService:
    """Resolve infrastructure execution actions into executable plans.

    Retrieve action and target definitions from their respective
    repositories and combine them into a validated execution plan.

    This service prepares execution metadata without running
    remote commands or scripts.
    """
    def __init__(self, target_repository: ExecutionTargetRepository,action_repository: ExecutionActionRepository):
        """Initialize the execution service.

        Args:
            target_repository: Repository used to retrieve
                infrastructure execution targets.
            action_repository: Repository used to retrieve
                configured execution actions.
        """
        self.target_repository = target_repository
        self.action_repository = action_repository

    def get_execution_plan(self, action_name: str) -> ExecutionPlan:
        """Build an execution plan for a configured infrastructure action.

        Retrieve the requested action and resolve its associated
        execution target.

        Combine the action and target information into a validated
        ExecutionPlan model.

        Args:
            action_name: Identifier of the execution action to resolve.

        Returns:
            ExecutionPlan: Validated execution plan containing
                the action, target, transport, runner, and script.

        Raises:
            ExecutionActionNotFoundError: If the requested execution
                action does not exist.
            ExecutionTargetNotFoundError: If the target referenced
                by the action does not exist.
        """
        action = self.action_repository.get_execution_action(action_name)

        if action is None:
            raise ExecutionActionNotFoundError(action_name)

        target = self.target_repository.get_execution_target(action.target)

        if target is None:
            raise ExecutionTargetNotFoundError(action.target, action_name)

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