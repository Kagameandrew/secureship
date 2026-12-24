# 001: Use Azure Container Apps

Status: accepted

Context: SecureShip is one small container. I need a cloud host that is cheap,
simple and supports managed identity and Key Vault.

Decision: Deploy to Azure Container Apps, not a full Kubernetes cluster.

Consequences: Lower cost and less to operate. I still learn Kubernetes
separately with a local kind cluster (stage E).
