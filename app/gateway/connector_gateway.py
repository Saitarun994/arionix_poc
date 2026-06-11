"""
Connector Gateway.

Responsibilities:
- Check whether the role can run the requested operation.
- Retrieve credentials from Credential Vault.
- Initialize the correct connector.
- Route the operation to the connector.
- TODO: Add audit logging, rate limits, circuit breaker, and scope enforcement.
"""

from typing import Any
from app.connectors.jira_connector import JiraConnector
from app.credential_vault.credential_vault import CredentialVault


class ConnectorGateway:
    """Gateway that controls access to external connectors."""

    def __init__(self, credential_vault: CredentialVault | None = None) -> None:
        self.credential_vault = credential_vault or CredentialVault()

    def execute(
        self,
        connector: str,
        operation: str,
        role: str,
        payload: dict[str, Any],
    ) -> dict[str, Any]:
        """Runs a connector operation through the gateway."""
        self._check_role(role, operation)

        # TODO: Replace this with connector registry lookup later.
        if connector != "jira":
            raise ValueError(f"Unsupported connector: {connector}")

        # Only the gateway retrieves credentials from the vault.
        credentials = self.credential_vault.get_credentials(connector) #Just "jira" for now

        jira_connector = JiraConnector(
            server=credentials["server"],
            email=credentials["email"],
            api_token=credentials["api_token"],
        )

        # TODO: Replace this if/else with operation routing from connector manifest.
        if operation == "read_ticket":
            result = jira_connector.read_ticket(
                issue_key=payload["issue_key"],
            )

        elif operation == "add_comment":
            result = jira_connector.add_comment(
                issue_key=payload["issue_key"],
                comment=payload["comment"],
            )

        else:
            raise ValueError(f"Unsupported operation: {operation}")

        # TODO: Write metadata-only audit log.
        # Example fields:
        # timestamp, connector, operation, role, status, issue_key.
        #
        # Do not log credentials or full sensitive payloads.

        # TODO: Update local gateway state file if needed.

        # TODO: Add rate limiting per connector/integration.

        # TODO: Add circuit breaker for repeated Jira failures.

        return {
            "connector": connector,
            "operation": operation,
            "status": "success",
            "data": result,
        }

    def _check_role(self, role: str, operation: str) -> None:
        """Checks if role can perform the operation."""

        #TODO: Move instructions to registry
        allowed_operations = {
            "reader": {"read_ticket"},
            "writer": {"read_ticket", "add_comment"},
            "admin": {"read_ticket", "add_comment"},
        }

        if role not in allowed_operations:
            raise PermissionError(f"Unknown role: {role}")

        if operation not in allowed_operations[role]:
            raise PermissionError(f"Role '{role}' cannot run '{operation}'")

