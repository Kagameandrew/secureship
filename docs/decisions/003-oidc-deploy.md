# 003: Deploy to Azure with OIDC

Status: accepted

Context: The pipeline needs access to Azure. Stored cloud passwords in GitHub
could leak.

Decision: Use OIDC federation, so GitHub proves its identity to Azure with
short-lived tokens.

Consequences: No cloud credentials stored in the repository. Setup is more
complex, and the Azure role must follow least privilege.
