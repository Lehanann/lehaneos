import pytest
from pytest_mock import MockerFixture
from lehaneos.integrations.iam.directory.user_directory_service import UserDirectoryService
from lehaneos.integrations.iam.exceptions import ActiveDirectorySearchError, \
    ActiveDirectoryOrganizationUnitNotFoundError, ActiveDirectoryUserNotFoundError
from lehaneos.integrations.iam.schemas.ad_user import ADUser


def test_list_users_success(mocker: MockerFixture) -> None:
    """Verify that the service returns users provided by the LDAP client."""

    expected_users = [ADUser(
        username="bcollard",
        distinguished_name="CN=Basile Collard,OU=Users,OU=LehanEOS_France,DC=lehaneos,DC=lan",
        parent_ou_dn="OU=Users,OU=LehanEOS_France,DC=lehaneos,DC=lan",
        is_disabled=False,
        user_principal_name="bcollard@lehaneos.lan",
        user_account_control=512
    ),
    ADUser(
        username="rrobelin",
        distinguished_name="CN=Roland Robelin,OU=Users,OU=LehanEOS_France,DC=lehaneos,DC=lan",
        parent_ou_dn="OU=Users,OU=LehanEOS_France,DC=lehaneos,DC=lan",
        is_disabled=False,
        user_principal_name="rrobelin@lehaneos.lan",
        user_account_control=512
        )]
    ldap_client = mocker.Mock()
    ldap_client.search_users.return_value=expected_users

    directory_service = UserDirectoryService(
        active_directory_client=ldap_client,
    )

    result = directory_service.list_users("Users")

    assert result == expected_users
    ldap_client.search_users.assert_called_once_with("Users")

def test_list_users_empty(mocker: MockerFixture) -> None:
    """Verify that the service returns an empty list when no users are found."""
    ldap_client = mocker.Mock()
    ldap_client.search_users.return_value = []

    directory_service = UserDirectoryService(
        active_directory_client=ldap_client,
    )

    result = directory_service.list_users("Users")
    assert result == []
    ldap_client.search_users.assert_called_once_with("Users")

def test_organization_unit_not_found(mocker: MockerFixture) -> None:
    """Verify that the service propagates an error for a missing organizational unit."""
    ldap_client = mocker.Mock()
    ldap_client.search_users.side_effect = ActiveDirectoryOrganizationUnitNotFoundError("Unknown")

    directory_service = UserDirectoryService(
        active_directory_client=ldap_client)

    with pytest.raises(ActiveDirectoryOrganizationUnitNotFoundError):
        directory_service.list_users("Unknown")

    ldap_client.search_users.assert_called_once_with("Unknown")

def test_get_user_success(mocker: MockerFixture) -> None:
    """Verify that the service returns the user provided by the LDAP client."""
    expected_user = ADUser(
        username="rrobelin",
        distinguished_name="CN=Roland Robelin,OU=Users,OU=LehanEOS_France,DC=lehaneos,DC=lan",
        parent_ou_dn="OU=Users,OU=LehanEOS_France,DC=lehaneos,DC=lan",
        is_disabled=False,
        user_principal_name="rrobelin@lehaneos.lan",
        user_account_control=512
        )

    ldap_client = mocker.Mock()
    ldap_client.search_user.return_value = expected_user

    directory_service = UserDirectoryService(
        active_directory_client=ldap_client
    )

    result = directory_service.get_user("rrobelin")
    assert result == expected_user
    ldap_client.search_user.assert_called_once_with("rrobelin")

def test_get_user_failure(mocker: MockerFixture) -> None:
    """Verify that the service raises an error when a user is not found."""
    ldap_client = mocker.Mock()
    ldap_client.search_user.return_value = None

    directory_service = UserDirectoryService(
        active_directory_client=ldap_client
    )

    with pytest.raises(ActiveDirectoryUserNotFoundError):
        directory_service.get_user("unknown")

    ldap_client.search_user.assert_called_once_with("unknown")