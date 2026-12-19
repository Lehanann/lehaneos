from lehaneos.core.logging_config import configure_logging
from lehaneos.integrations.iam.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.iam.directory.group_directory_service import GroupDirectoryService
configure_logging()

ldap_client = ActiveDirectoryClient()
ldap_client.connect()
group_directory_service = GroupDirectoryService(ldap_client)

groups = group_directory_service.list_groups("Grouptest")

print(groups)
for group in groups:
    print(group.name)
    print(group.distinguished_name)
    print(group.members)
    print(group.members_dn, "\n")

if __name__ == "__main__":
    pass
