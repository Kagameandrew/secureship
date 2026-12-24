# SecureShip architecture

Target design. Parts are built in stages.

```mermaid
flowchart LR
  Dev["Developer"]
  User["User"]
  subgraph GitHub
    Repo["Repository"]
    CI["Pipeline<br/>secrets, SAST, SCA, DAST"]
    GHCR[("Container registry")]
  end
  subgraph Azure
    ACA["Container Apps<br/>SecureShip API"]
    KV["Key Vault"]
    LA["Log Analytics"]
    Entra["Entra ID"]
  end
  Dev -->|git push| Repo --> CI
  CI -->|signed image and SBOM| GHCR
  CI -->|OIDC deploy| ACA
  GHCR -->|pull image| ACA
  User -->|HTTPS| ACA
  ACA -->|managed identity| KV
  ACA -->|logs| LA
  Entra -.->|MFA and roles| Dev
```

## Trust boundaries
- Internet to API: untrusted users reach the app over HTTPS.
- GitHub to Azure: the pipeline deploys using OIDC, with no stored cloud password.
- App to Key Vault: the app uses a managed identity, with no secrets in code.
