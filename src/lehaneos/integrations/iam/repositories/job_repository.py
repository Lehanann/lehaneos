from pathlib import Path
from lehaneos.settings.settings import settings

from lehaneos.core.persistence.yaml_repository import YamlRepository

from lehaneos.integrations.iam.schemas.job import Job

class JobRepository(YamlRepository):
    """Provide access to job definitions stored in YAML configuration files."""

    PATH_FILE: Path = Path(settings.business_referentials_path / "job.yaml")

    def get_job(self, job_name: str) -> Job | None:
        """Retrieve a job definition by its identifier.

        Args:
            job_name: Identifier of the job defined in the YAML configuration.

        Returns:
            Job | None: The matching job definition, or None if no job
                matches the specified identifier.
        """

        data = self._load()
        if data is None:
            return None

        job = data["jobs"].get(job_name)

        if job is None:
            return None

        return Job.model_validate(job)

    def list_jobs(self) -> list[Job]:
        """Retrieve all job definitions from the YAML configuration.

        Returns:
            list[Job]: Configured job definitions, or an empty list
                if no configuration data is available.
        """
        data = self._load()

        if data is None:
            return []

        return [Job.model_validate(job) for job in data["jobs"].values()]

    def list_jobs_with_key(self) -> dict[str, Job]:
        """Retrieve job definitions indexed by their configuration keys.

        Preserve the identifiers defined in the YAML configuration
        and associate each identifier with its validated Job model.

        Returns:
            dict[str, Job]: Job definitions indexed by their configuration
                keys, or an empty dictionary if no configuration data
                is available.
        """
        data = self._load()

        if data is None:
            return {}

        return {
            key: Job.model_validate(job)
            for key, job in data["jobs"].items()
        }
