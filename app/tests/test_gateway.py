"""Manual test for ConnectorGateway execute flow."""

import os
from datetime import datetime, timezone
from pprint import pprint

from dotenv import load_dotenv

from app.gateway.connector_gateway import ConnectorGateway


def print_section(title: str) -> None:
    """Prints a readable test section header."""
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)


def build_comment(role: str) -> str:
    """Builds a short timestamped Jira comment."""
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    return f"Gateway POC comment | role={role} | utc={timestamp}"


def main() -> None:
    """Tests gateway execute calls from terminal."""
    load_dotenv()

    issue_key = os.getenv("JIRA_TEST_ISSUE_KEY")
    if not issue_key:
        raise RuntimeError("Missing JIRA_TEST_ISSUE_KEY in .env")

    gateway = ConnectorGateway()

    print_section("ROLE=reader | ACTION=read_ticket | EXPECTED=success")
    read_result = gateway.execute(
        connector="jira",
        operation="read_ticket",
        role="reader",
        payload={"issue_key": issue_key},
    )
    pprint(read_result)

    print_section("ROLE=writer | ACTION=add_comment | EXPECTED=success")
    writer_comment_result = gateway.execute(
        connector="jira",
        operation="add_comment",
        role="writer",
        payload={
            "issue_key": issue_key,
            "comment": build_comment("writer"),
        },
    )
    pprint(writer_comment_result)

    print_section("ROLE=admin | ACTION=read_ticket | EXPECTED=success")
    admin_read_result = gateway.execute(
        connector="jira",
        operation="read_ticket",
        role="admin",
        payload={"issue_key": issue_key},
    )
    pprint(admin_read_result)

    print_section("ROLE=admin | ACTION=add_comment | EXPECTED=success")
    admin_comment_result = gateway.execute(
        connector="jira",
        operation="add_comment",
        role="admin",
        payload={
            "issue_key": issue_key,
            "comment": build_comment("admin"),
        },
    )
    pprint(admin_comment_result)

    print_section("ROLE=reader | ACTION=add_comment | EXPECTED=blocked")
    try:
        gateway.execute(
            connector="jira",
            operation="add_comment",
            role="reader",
            payload={
                "issue_key": issue_key,
                "comment": build_comment("reader"),
            },
        )
    except PermissionError as error:
        print(f"Blocked as expected: {error}")

    print_section("Gateway execute test completed")


if __name__ == "__main__":
    main()