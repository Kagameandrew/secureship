# 002: Sign images with keyless Cosign

Status: accepted

Context: Signing images proves who built them. A long-lived signing key can be
stolen.

Decision: Use keyless signing, where the pipeline identity is tied to the signature.

Consequences: No private key to protect or rotate. Verification depends on the
repository and workflow identity being correct.
