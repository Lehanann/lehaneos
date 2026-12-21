import pytest
from pytest_mock import MockerFixture

from lehaneos.integrations.iam.exceptions import ActiveDirectorySearchError, \
    ActiveDirectoryOrganizationUnitNotFoundError
from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.iam.mappers import ADUserMapper, ADGroupMapper
from lehaneos.integrations.iam.schemas.ad_group import ADGroup
from lehaneos.integrations.iam.schemas.ad_user import ADUser
from lehaneos.settings.settings import settings


def test_search_success(mocker: MockerFixture) -> None:
    """Verify that a successful LDAP search returns the matching entries."""
    ldap_client = ActiveDirectoryClient()
    ldap_client.connection = mocker.Mock()

    ldap_client.connection.search.return_value = True
    ldap_client.connection.result = {"result": 0}
    fake_entry = mocker.Mock()
    ldap_client.connection.entries = [fake_entry]

    result = ldap_client.search(
        search_base="OU=Users,DC=lehaneos,DC=lan",
        search_filter="(objectClass=user)",
    )

    assert result == [fake_entry]
    ldap_client.connection.search.assert_called_once_with(
        search_base="OU=Users,DC=lehaneos,DC=lan",
        search_filter="(objectClass=user)",
        attributes=["*"],
        search_scope="SUBTREE",
    )


def test_search_empty(mocker: MockerFixture) -> None:
    """Verify that a successful LDAP search returns an empty list when no entries match."""
    ldap_client = ActiveDirectoryClient()
    ldap_client.connection = mocker.Mock()
    ldap_client.connection.search.return_value = True
    ldap_client.connection.result = {"result": 0}
    ldap_client.connection.entries = []
    result = ldap_client.search(
        search_base="OU=Users,DC=lehaneos,DC=lan",
        search_filter="(objectClass=user)",
    )

    assert result == []
    ldap_client.connection.search.assert_called_once_with(
        search_base="OU=Users,DC=lehaneos,DC=lan",
        search_filter="(objectClass=user)",
        attributes=["*"],
        search_scope="SUBTREE",
    )


def test_search_failure(mocker: MockerFixture) -> None:
    """Verify that an unsuccessful LDAP search raises a technical error."""
    ldap_client = ActiveDirectoryClient()
    ldap_client.connection = mocker.Mock()
    ldap_client.connection.search.return_value = False
    ldap_client.connection.result = {"result": 32}

    with pytest.raises(ActiveDirectorySearchError) as exc_info:
        ldap_client.search(
        search_base="OU=Unknown,DC=lehaneos,DC=lan",
        search_filter="(objectClass=user)",
        )

    assert exc_info.value.result_code == 32

    ldap_client.connection.search.assert_called_once_with(
        search_base="OU=Unknown,DC=lehaneos,DC=lan",
        search_filter="(objectClass=user)",
        attributes=["*"],
        search_scope="SUBTREE",
    )


def test_search_users_success(mocker: MockerFixture) -> None:
    """Verify that LDAP search results are mapped to Active Directory users."""
    ldap_client = ActiveDirectoryClient()
    ldap_client.search = mocker.Mock()
    mock_mapper = mocker.patch.object(ADUserMapper, "entry_to_user")
    fake_entry = mocker.Mock()
    ldap_client.search.return_value = [fake_entry]
    expected_users = [
        ADUser(
            username="bcollard",
            distinguished_name="CN=Basile Collard,OU=Users,OU=LehanEOS_France,DC=lehaneos,DC=lan",
            parent_ou_dn="OU=Users,OU=LehanEOS_France,DC=lehaneos,DC=lan",
            is_disabled=False,
            user_principal_name="bcollard@lehaneos.lan",
            user_account_control=512
        ),
    ]
    mock_mapper.return_value = expected_users[0]

    result = ldap_client.search_users("Users")
    assert result == expected_users
    mock_mapper.assert_called_once_with(fake_entry)


def test_search_users_ou_not_found(mocker: MockerFixture) -> None:
    """Verify that a missing user OU raises the expected business error."""
    ldap_client = ActiveDirectoryClient()

    ldap_client.search = mocker.Mock(
        side_effect=ActiveDirectorySearchError(32)
    )

    with pytest.raises(ActiveDirectoryOrganizationUnitNotFoundError):
        ldap_client.search_users("Unknown")

    ldap_client.search.assert_called_once_with(
        f"OU=Unknown,{settings.full_root_ou}",
        "(&(objectCategory=person)(objectClass=user))",
    )


def test_search_groups_success(mocker: MockerFixture) -> None:
    """Verify that LDAP search results are mapped to security groups."""
    ldap_client = ActiveDirectoryClient()

    fake_entry = mocker.Mock()

    expected_group = ADGroup(
        name="GRP_DEPT_IT",
        distinguished_name=(
            "CN=GRP_DEPT_IT,OU=Departments,"
            "OU=Groups,OU=LehanEOS_France,"
            "DC=lehaneos,DC=lan"
        ),
    )

    ldap_client.search = mocker.Mock(
        return_value=[fake_entry]
    )

    mock_mapper = mocker.patch.object(
        ADGroupMapper,
        "entry_to_group",
        return_value=expected_group,
    )

    result = ldap_client.search_groups("Departments")

    assert result == [expected_group]

    mock_mapper.assert_called_once_with(fake_entry)


def test_search_groups_ou_not_found(mocker: MockerFixture) -> None:
    """Verify that a missing group OU raises the expected business error."""
    ldap_client = ActiveDirectoryClient()

    ldap_client.search = mocker.Mock(
        side_effect=ActiveDirectorySearchError(32)
    )

    with pytest.raises(ActiveDirectoryOrganizationUnitNotFoundError):
        ldap_client.search_groups("Unknown")

    ldap_client.search.assert_called_once_with(
        f"OU=Unknown,{settings.groups_dn}",
        (
            f"(&(objectCategory=group)"
            f"(groupType:{ldap_client.LDAP_MATCHING_RULE_BIT_AND}:="
            f"{ldap_client.AD_SECURITY_GROUP_FLAG}))"
        ),
    )