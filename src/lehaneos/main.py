from lehaneos.core.logging_config import configure_logging
from lehaneos.integrations.collaborative_share.services.collaborative_share_provisioning_service import CollaborativeShareProvisioningService
from lehaneos.integrations.active_directory.ldap_client import ActiveDirectoryClient
from lehaneos.integrations.collaborative_share.builders.collaborative_share_builder import CollaborativeShareBuilder

configure_logging()

members_rw = ["rrobelin"]
members_ro = ["ecolomb"]
ldap_client = ActiveDirectoryClient()
ldap_client.connect()
share=ldap_client.search_organizational_unit("Shared")
print(share.distinguished_name)
collaborative_share = CollaborativeShareProvisioningService(ldap_client, CollaborativeShareBuilder())

share_provisioning=collaborative_share.provision("  Appel d'offre  ","bcollard",members_rw, members_ro)
print(share_provisioning)
print(share_provisioning.directory_path)

if __name__ == "__main__":
    pass
