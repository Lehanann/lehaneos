import logging
from pathlib import Path

import yaml

logger = logging.getLogger(__name__)


class YamlRepository:
    """Provide a reusable base for YAML-backed configuration repositories.

    Load configuration data from a repository-specific YAML file
    and expose the parsed content to specialized repositories.

    Subclasses define the configuration file path through PATH_FILE.
    """
    PATH_FILE = Path

    def _load(self) -> dict | None:
        """Load and parse the repository's YAML configuration file.

        Read the configured YAML file and deserialize its content
        using safe YAML loading.

        Return None when the file does not exist, contains no data,
        or cannot be parsed successfully.

        Returns:
            dict | None: Parsed YAML configuration data, or None
                if the file is missing, empty, or contains invalid YAML.
        """
        try:
            with open(self.PATH_FILE, "r") as file:
                config = yaml.safe_load(file)
                if config is None:
                    return None

                return config
        except FileNotFoundError:
            logger.error(
                "Organization configuration file not found: %s", self.PATH_FILE
            )
            return None
        except yaml.YAMLError as exc:
            logger.error("Unable to read organization.yaml: %s", exc)
            return None
