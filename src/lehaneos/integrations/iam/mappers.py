from datetime import datetime, timezone

from ldap3 import Entry
from ldap3.utils.dn import to_dn

from lehaneos.integrations.iam.schemas.ad_group import ADGroup
from lehaneos.integrations.iam.schemas.ad_organizational_unit import ADOrganizationalUnit
from lehaneos.integrations.iam.schemas.ad_user import ADUser


class ADUserMapper:
    """Convert LDAP user entries into validated Active Directory user models."""
    @staticmethod
    def entry_to_user(entry: Entry) -> ADUser:
        """Convert an LDAP user entry into an Active Directory user model.

        Extract identity, organizational, account status, and group
        membership attributes from the LDAP entry.

        Normalize account expiration values representing accounts
        that never expire.

        Args:
            entry: LDAP user entry returned by ldap3.

        Returns:
            ADUser: Validated Active Directory user information.
        """
        data = entry.entry_attributes_as_dict
        account_expires = data.get("accountExpires", [None])[0]
        if account_expires in (
                datetime.min.replace(year=1601, tzinfo=timezone.utc),
                datetime.max.replace(tzinfo=timezone.utc)
        ):
            account_expires = None

        return ADUser(
            username=data["sAMAccountName"][0],
            email=data.get("mail", [None])[0],
            first_name=data.get("givenName", [None])[0],
            last_name=data.get("sn", [None])[0],
            phone_number=data.get("telephoneNumber", [None])[0],
            mobile_phone=data.get("mobile", [None])[0],
            display_name=data.get("displayName", [None])[0],
            distinguished_name=data["distinguishedName"][0],
            parent_ou_dn=",".join(to_dn(data["distinguishedName"][0])[1:]),
            is_disabled = bool(data["userAccountControl"][0] & 2),
            department=data.get("department", [None])[0],
            account_expires=account_expires,
            user_principal_name=data["userPrincipalName"][0],
            user_account_control=data["userAccountControl"][0],
            proxy_addresses=data.get("proxyAddresses", []),
            groups_dn=data.get("memberOf", []),
            groups=[
                dn.split(",")[0].replace("CN=", "") for dn in data.get("memberOf", [])
            ],
            description=data.get("description", [None])[0],
            title=data.get("title", [None])[0],
            company=data.get("company", [None])[0],
            street_address=data.get("streetAddress", [None])[0],
            city=data.get("l", [None])[0],
            country=data.get("c", [None])[0],
            office=data.get("physicalDeliveryOfficeName", [None])[0],
        )

class ADGroupMapper:
    """Convert LDAP group entries into validated Active Directory group models."""
    @staticmethod
    def entry_to_group(entry: Entry) -> ADGroup:
        """Convert an LDAP group entry into an Active Directory group model.

        Extract the group identity, distinguished name, membership
        information, and available metadata.

        Args:
            entry: LDAP group entry returned by ldap3.

        Returns:
            ADGroup: Validated Active Directory group information.
        """

        data = entry.entry_attributes_as_dict
        return ADGroup(
            name=data.get("name", [None])[0],
            distinguished_name=data.get("distinguishedName", [None])[0],
            members_dn=data.get("member", []),
            members=[
                dn.split(",")[0].replace("CN=", "") for dn in data.get("member", [])
            ],
            description=data.get("description", [None])[0],
            created_at=data.get("whenCreated", [None])[0],
            updated_at=data.get("whenChanged", [None])[0],
        )

class ADOrganizationalUnitMapper:
    """Convert LDAP organizational unit entries into validated models."""
    @staticmethod
    def entry_to_organizational_unit(entry: Entry) -> ADOrganizationalUnit:
        """Convert an LDAP entry into an Active Directory organizational unit model.

        Extract the organizational unit name, distinguished name,
        and available creation and modification timestamps.

        Args:
            entry: LDAP organizational unit entry returned by ldap3.

        Returns:
            ADOrganizationalUnit: Validated organizational unit information.
        """
        data = entry.entry_attributes_as_dict
        return ADOrganizationalUnit(
            distinguished_name=data.get("distinguishedName", [None])[0],
            organizational_unit_name= data.get("ou", [None])[0],
            created_at=data.get("whenCreated", [None])[0],
            updated_at=data.get("whenChanged", [None])[0],
        )

