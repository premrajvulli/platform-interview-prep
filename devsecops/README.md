[Interview preparation](../README.md)

# DevSecOps • Review a release end to end

A team changes a Python API. It needs to reach a Kubernetes cluster without exposing build secrets, promoting the wrong image or losing the ability to roll back. Use this release as the common example through the six chapters.

```mermaid
flowchart TD
  A[Pull request] --> B[Tests and source checks]
  B --> C[Dependencies and IaC]
  C --> D[Build once]
  D --> E[Scan image and record SBOM]
  E --> F[Verify provenance and digest]
  F --> G[Staging checks]
  G --> H{Release policy}
  H -->|Pass| I[Canary and health checks]
  H -->|Hold| J[Owner and remediation]
  I -->|Regression| K[Previous digest]
```

| Chapter | Tools to explain | Evidence to produce |
| --- | --- | --- |
| [1. Source and pipelines](pipelines.md) | Git, GitLab CI, Jenkins, GitHub Actions, secret detection | Trust boundaries and release identity |
| [2. Application testing](application.md) | SonarQube, Fortify, Black Duck, Dependency-Check, ZAP, 42Crunch | A finding with an owner, supporting evidence and a retest |
| [3. Supply chain](supply-chain.md) | Docker, Trivy, Syft, Cosign, Xray, artifact registries | Image digest, inventory and signed provenance |
| [4. Kubernetes](kubernetes.md) | kubectl, Helm, admission, NetworkPolicy, Argo CD | A restricted workload and a rollback diagnosis |
| [5. Cloud security](cloud.md) | IAM, KMS, Vault, Terraform, AWS, GCP | A temporary identity and scoped permissions |
| [6. Detection and response](response.md) | Prometheus, Grafana, Loki, audit logs, Falco, OPA | An alert, investigation timeline and release decision |

## Run a release review

From the repository root use `python3 -m drills.gate`. It evaluates six invented release records. Read the [decision code](../drills/gate.py) and [tests](../drills/test_gate.py). Modify the fixture in a local copy to represent a scanner outage. Explain why an empty report and a successful scan with no findings require different decisions.

For each tool be able to describe the input, its trust level, the output, common false positives, where the check runs, who remediates a failure and how you verify the fix. Use only authorized test environments and synthetic records for exercises.
