from lehaneos.core.execution.repositories.action_repository import ExecutionActionRepository

def test_get_execution_action() -> None:

    execution_action_repository = ExecutionActionRepository()
    action = execution_action_repository.get_execution_action("create_user")

    assert action is not None
    assert action.name == "create_user"
    assert action.target == "active_directory"
    assert action.script == "create-user.ps1"
