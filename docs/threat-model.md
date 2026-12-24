# SecureShip threat model (STRIDE)

Based on docs/architecture.md. Each threat has a control and the lab stage that builds it.

| ID | Where | STRIDE | Threat | Control | Stage |
|----|-------|--------|--------|---------|-------|
| T1 | Internet to API | Spoofing | Attacker guesses the admin password on /login | Strong password from Key Vault, rate limiting, token-based login | D, F |
| T2 | Repository | Tampering | Malicious or insecure code is merged | Branch protection, required pipeline checks, reviews | B |
| T3 | Registry to Azure | Spoofing | A fake or unsigned image is deployed | Cosign signature check, Kyverno policy | C, E |
| T4 | Pipeline | Tampering | A vulnerable dependency enters the image | Trivy scan, SBOM, blocked builds | B, C |
| T5 | Repository | Information disclosure | A secret is committed to git | Gitleaks, pre-commit hook, secrets in Key Vault | B, C, F |
| T6 | Internet to API | Information disclosure | Traffic is intercepted | HTTPS with TLS certificates | D, F |
| T7 | API | Denial of service | Flood of requests takes the app down | Rate limiting, resource limits, autoscale limits | E, F |
| T8 | Container | Elevation of privilege | Compromised app gains root in the container | Non-root user, read-only filesystem, minimal image | B, E |
| T9 | GitHub to Azure | Elevation of privilege | Stolen deploy credentials give control of Azure | OIDC with no stored credentials, least-privilege role | F |
| T10 | Operations | Repudiation | Nobody can prove who changed or deployed what | Pipeline logs, Azure activity logs, KQL queries | G |

## Next to add
- Two more threats I identified myself.
- Likelihood and impact rating for each threat (done in the vulnerability register).
