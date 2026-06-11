# Connector Gateway POC

Basic Python POC for an Arionix-style Connector Gateway.

The goal is to prove that Jira read/write operations can go through a gateway layer instead of calling Jira directly.

## What This POC Does

- Connects to a Jira trial project
- Reads a Jira ticket
- Adds a comment to a Jira ticket
- Routes all Jira operations through `ConnectorGateway`
- Retrieves Jira credentials through `CredentialVault`
- Tests basic roles:
  - `reader` = read only
  - `writer` = read/write
  - `admin` = read/write

## Project Flow

```text
test_gateway.py
  -> ConnectorGateway.execute()
    -> CredentialVault.get_credentials()
    -> JiraConnector.read_ticket() / add_comment()
      -> Jira API
```

## Poetry Setup

Install dependencies:

```bash
pip install poetry
```

```bash
poetry install
```

Setup credentials in `.env`, then run:

```bash
python -m app.tests.test_gateway
```