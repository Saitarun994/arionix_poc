"""
Jira read/write logic
"""

"""Jira connector for basic read/write operations."""

from typing import Any
from jira import JIRA
from jira.exceptions import JIRAError


class JiraConnector:
    """Handles Jira API calls for the Connector Gateway."""

    def __init__(self, server: str, email: str, api_token: str) -> None:
        self.client = JIRA(
            server=server,
            basic_auth=(email, api_token),
        )

    def read_ticket(self, issue_key: str) -> dict[str, Any]:
        """Reads a Jira ticket by issue key."""
        try:
            issue = self.client.issue(issue_key)

            return {
                "key": issue.key,
                "summary": issue.fields.summary,
                "description": issue.fields.description,
                "status": issue.fields.status.name,
                "issue_type": issue.fields.issuetype.name,
            }

        except JIRAError as e:
            raise RuntimeError(f"Failed to read Jira ticket: {issue_key}") from e

    def add_comment(self, issue_key: str, comment: str) -> dict[str, Any]:
        """Adds a comment to a Jira ticket."""
        try:
            self.client.add_comment(issue_key, comment)

            return {
                "key": issue_key,
                "comment_added": True,
            }

        except JIRAError as e:
            raise RuntimeError(f"Failed to add comment to Jira ticket: {issue_key}") from e
        

        
"""
#??? Uncomment for health check
if __name__ == "__main__":
    import os
    from datetime import datetime
    from dotenv import load_dotenv

    load_dotenv()

    server = os.getenv("JIRA_SERVER")
    email = os.getenv("JIRA_EMAIL")
    api_token = os.getenv("JIRA_API_TOKEN")
    issue_key = os.getenv("JIRA_TEST_ISSUE_KEY")

    if not all([server, email, api_token, issue_key]):
        raise RuntimeError(
            "Missing one of: JIRA_SERVER, JIRA_EMAIL, "
            "JIRA_API_TOKEN, JIRA_TEST_ISSUE_KEY"
        )

    connector = JiraConnector(
        server=server,
        email=email,
        api_token=api_token,
    )

    print("\nReading Jira ticket...")
    ticket = connector.read_ticket(issue_key)
    print(ticket)

    print("\nAdding Jira comment...")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    result = connector.add_comment(
        issue_key,
        f"Test comment from Arionix Connector Gateway POC. Timestamp: {timestamp}",
    )

    print(result)

    print("\nJira connector test completed.")"""