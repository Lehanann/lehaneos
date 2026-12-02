import pytest
from pytest_mock import MockerFixture
from lehaneos.core.execution.services.execution_service import ExecutionService
from lehaneos.core.execution.exceptions import ExecutionActionNotFoundError, ExecutionTargetNotFoundError

def test_get_execution_plan(mocker: MockerFixture) -> None:
    execution_action = mocker.Mock()

    execution_action.name = "create_user"
    execution_action.target = "active_directory"
    execution_action.script = "create-user.ps1"

    action_repository = mocker.Mock()
    action_repository.get_execution_action.return_value = execution_action

    execution_target = mocker.Mock()
    execution_target.identifier = "active_directory"
    execution_target.name = "DC01"
    execution_target.host = "dc01.lehaneos.lan"
    execution_target.platform = "windows"
    execution_target.transport = "ssh"
    execution_target.description = "Contrôleur de domaine principal"

    target_repository = mocker.Mock()
    target_repository.get_execution_target.return_value = execution_target

    service = ExecutionService(
        action_repository=action_repository,
        target_repository=target_repository
    )

    result = service.get_execution_plan("create_user")

    assert result.action_name == "create_user"

    assert result.target_identifier == "active_directory"
    assert result.target_name == "DC01"

    assert result.host == "dc01.lehaneos.lan"
    assert result.platform == "windows"
    assert result.transport == "ssh"

    assert result.script == "create-user.ps1"
    action_repository.get_execution_action.assert_called_once_with(
        "create_user"
    )

    target_repository.get_execution_target.assert_called_once_with(
        "active_directory"
    )

def test_action_not_found(mocker: MockerFixture) -> None:

    action_repository = mocker.Mock()
    action_repository.get_execution_action.return_value = None

    target_repository = mocker.Mock()

    service = ExecutionService(
        action_repository=action_repository,
        target_repository=target_repository
    )
    with pytest.raises(ExecutionActionNotFoundError):
        service.get_execution_plan("create_user")

    target_repository.get_execution_target.assert_not_called()

def test_target_not_found(mocker: MockerFixture) -> None:
    execution_action = mocker.Mock()

    execution_action.name = "create_user"
    execution_action.target = "active_directory"
    execution_action.script = "create-user.ps1"

    action_repository = mocker.Mock()
    action_repository.get_execution_action.return_value = execution_action

    target_repository = mocker.Mock()
    target_repository.get_execution_target.return_value = None

    service = ExecutionService(
        action_repository=action_repository,
        target_repository=target_repository
    )

    with pytest.raises(ExecutionTargetNotFoundError):
        service.get_execution_plan("create_user")

    action_repository.get_execution_action.assert_called_once_with(
        "create_user"
    )
    target_repository.get_execution_target.assert_called_once_with(
        "active_directory"
    )