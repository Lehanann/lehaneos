import pytest
from pytest_mock import MockerFixture

from lehaneos.integrations.iam.directory.group_directory_service import GroupDirectoryService
from lehaneos.integrations.iam.exceptions import (
    ActiveDirectoryOrganizationUnitNotFoundError,
    ActiveDirectoryGroupNotFoundError
)
from lehaneos.integrations.iam.schemas.ad_group import ADGroup


def test_list_groups_success(mocker:MockerFixture) -> None:
    """Verify that the service returns security groups provided by the LDAP client."""
    expected_groups = [
        ADGroup(
            name="GRP_CHIFFRAGE_RO",
            distinguished_name="CN=GRP_CHIFFRAGE_RO,OU=Shared,OU=Groups,OU=LehanEOS_France,DC=lehaneos,DC=lan",
        ),
        ADGroup(
            name="GRP_CHIFFRAGE_RW",
            distinguished_name="CN=GRP_CHIFFRAGE_RW,OU=Shared,OU=Groups,OU=LehanEOS_France,DC=lehaneos,DC=lan"
        ),
        ADGroup(
            name="GRP_PURCHASING_IT_RW",
            distinguished_name="CN=GRP_PURCHASING_IT_RW,OU=Shared,OU=Groups,OU=LehanEOS_France,DC=lehaneos,DC=lan"
        ),
        ADGroup(
            name="GRP_PURCHASING_IT_RO",
            distinguished_name="CN=GRP_PURCHASING_IT_RO,OU=Shared,OU=Groups,OU=LehanEOS_France,DC=lehaneos,DC=lan"
        )
    ]

    ldap_client = mocker.Mock()
    ldap_client.search_groups.return_value = expected_groups

    directory_service = GroupDirectoryService(
        active_directory_client=ldap_client
    )

    result = directory_service.list_groups("Shared")
    assert result == expected_groups
    ldap_client.search_groups.assert_called_once_with("Shared")


def test_list_groups_empty(mocker: MockerFixture) -> None:
    """Verify that the service returns an empty list when no security groups are found."""
    ldap_client = mocker.Mock()
    ldap_client.search_groups.return_value = []

    directory_service = GroupDirectoryService(
        active_directory_client=ldap_client
    )

    result = directory_service.list_groups("Shared")
    assert result == []
    ldap_client.search_groups.assert_called_once_with("Shared")


def test_organization_unit_not_found(mocker: MockerFixture) -> None:
    """Verify that the service propagates an error for a missing organizational unit."""
    ldap_client = mocker.Mock()
    ldap_client.search_groups.side_effect = ActiveDirectoryOrganizationUnitNotFoundError("Unknown")

    directory_service = GroupDirectoryService(
        active_directory_client=ldap_client
    )

    with pytest.raises(ActiveDirectoryOrganizationUnitNotFoundError):
        directory_service.list_groups("Unknown")
    ldap_client.search_groups.assert_called_once_with("Unknown")


def test_get_group_members_success(mocker: MockerFixture) -> None:
    """Verify that the service returns members of an existing group."""
    members = ["Roland Robelin", "Basile Collard", "Eric Colomb"]
    ldap_client = mocker.Mock()
    ldap_client.get_group_members.return_value = members

    directory_service = GroupDirectoryService(
        active_directory_client=ldap_client
    )

    result = directory_service.get_group_members("GRP_CHIFFRAGE_RW")
    assert result == members
    ldap_client.get_group_members.assert_called_once_with("GRP_CHIFFRAGE_RW")


def test_get_group_members_empty(mocker: MockerFixture) -> None:
    """Verify that the service returns an empty list when a group has no members."""
    ldap_client = mocker.Mock()
    ldap_client.get_group_members.return_value = []

    directory_service = GroupDirectoryService(
        active_directory_client=ldap_client
    )

    result = directory_service.get_group_members("GRP_CHIFFRAGE_RO")
    assert result == []
    ldap_client.get_group_members.assert_called_once_with("GRP_CHIFFRAGE_RO")


def test_get_group_members_failure(mocker: MockerFixture) -> None:
    """Verify that the service propagates an error when a group is not found."""
    ldap_client = mocker.Mock()
    ldap_client.get_group_members.side_effect = ActiveDirectoryGroupNotFoundError("unknown")

    directory_service = GroupDirectoryService(
        active_directory_client=ldap_client
    )

    with pytest.raises(ActiveDirectoryGroupNotFoundError):
        directory_service.get_group_members("unknown")

    ldap_client.get_group_members.assert_called_once_with("unknown")
