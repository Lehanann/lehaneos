from lehaneos.core.exceptions.base import LehaneosTechnicalError


class ExecutionActionNotFoundError(LehaneosTechnicalError):
    def __init__(self, action_name: str):
        self.action_name = action_name
        super().__init__(
            message=f'Execution action "{self.action_name}" not found.',
            code="EXECUTION_ACTION_NOT_FOUND"
        )

class ExecutionTargetNotFoundError(LehaneosTechnicalError):
    def __init__(self, action_target: str, action_name: str):
        self.action_name = action_name
        self.action_target = action_target
        super().__init__(
            message=f'Execution target "{self.action_target}" referenced by action "{self.action_name}" was not found.',
            code="EXECUTION_TARGET_NOT_FOUND"
        )

class ExecutionUnsupportedRunnerError(LehaneosTechnicalError):
    def __init__(self,runner_name: str):
        self.runner_name = runner_name
        super().__init__(
            message=f'Execution runner {self.runner_name} is not supported.',
            code="EXECUTION_UNSUPPORTED_RUNNER"
        )