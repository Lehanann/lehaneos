from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

_DEFAULT_ROOT = Path(__file__).resolve().parents[1]

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # ==================================================================
    # Paths
    # ==================================================================

    root_path:Path = Field(default = _DEFAULT_ROOT)

    referentials_path: Path = Field(default = _DEFAULT_ROOT / "referentials")

    business_referentials_path: Path = Field(default = _DEFAULT_ROOT / "referentials" / "business")

    infrastructure_referentials_path: Path = Field(default = _DEFAULT_ROOT / "referentials" / "infrastructure")



    # ==================================================================
    # Active Directory
    # ==================================================================
    ad_server: str = Field(default="DC01.domain.local")
    ad_domain: str = Field(default="domain.local")
    ad_username: str = Field(default="")
    ad_password: SecretStr = Field(default=SecretStr(""))
    ad_base_dn: str = Field(default="DC=DOMAIN,DC=LOCAL")
    ad_root_ou: str = Field(default="")
    ad_users_ou: str = Field(default="OU=Users")
    ad_groups_ou: str = Field(default="OU=Groups")
    ad_port: int = Field(default=389)

    @property
    def full_root_ou(self) -> str:
        return f"{self.ad_root_ou},{self.ad_base_dn}"

    @property
    def users_dn(self) -> str:
        return f"{self.ad_users_ou},{self.ad_root_ou},{self.ad_base_dn}"

    @property
    def groups_dn(self) -> str:
        return f"{self.ad_groups_ou},{self.ad_root_ou},{self.ad_base_dn}"

    # ==================================================================
    # SSH
    # ==================================================================
    ssh_host: str = Field(default="localhost")
    ssh_port: int = Field(default=22)
    ssh_username: str = Field(default="")
    ssh_password: str = Field(default="")
    ssh_private_key: str = Field(default="")
    ssh_encoding: str = Field(default="utf-8")

    # ==================================================================
    # SHARE
    # ==================================================================
    share_root_path: str = Field(default="/mnt/share")
    share_cn: str = Field(default="Shared")

settings = Settings()
