"""
Credential Vault.

For this POC, credentials are loaded from .env.

Only ConnectorGateway should call this file directly.

TODO:
- Replace .env lookup with real encrypted vault.
- Add per-tenant integration_id support.
- Add credential rotation.
- Add credential access audit logging.
- Never return credentials through API responses.
"""
import os
from dotenv import load_dotenv


class CredentialVault:
    """Returns connector credentials to the Connector Gateway."""

    def __init__(self) -> None:
        load_dotenv()

    def get_credentials(self, connector: str) -> dict[str, str]:
        """Gets credentials for a connector."""
        #TODO: registry link to all connector names
        if connector != "jira":
            raise ValueError(f"Unsupported connector credentials: {connector}")

        return self._get_jira_credentials()

    def _get_jira_credentials(self) -> dict[str, str]:
        """Gets Jira credentials from environment variables."""
        credentials = {
            "server": os.getenv("JIRA_SERVER"),
            "email": os.getenv("JIRA_EMAIL"),
            "api_token": os.getenv("JIRA_API_TOKEN"),
        }

        missing = [key for key, value in credentials.items() if not value]
        if missing:
            raise RuntimeError(f"Missing Jira credentials: {missing}")

        return credentials
