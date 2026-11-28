from lehaneos.core.execution.repositories.target_repository import ExecutionTargetRepository

def test_get_execution_target_() -> None:

    execution_target_repository = ExecutionTargetRepository()
    target = execution_target_repository.get_execution_target("active_directory")

    assert target is not None
    assert target.identifier == "active_directory"
    assert target.name == "DC01"
    assert target.host == "dc01.lehaneos.lan"
    assert target.platform == "windows"
    assert target.transport == "ssh"
    assert target.description == "Contrôleur de domaine principal"
