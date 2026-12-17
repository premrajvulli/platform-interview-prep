[DevSecOps index](README.md)

# 5. Cloud security and infrastructure as code

**Problem.** A service in Kubernetes needs read access to approved model artifacts and write access to its own predictions. An overbroad identity could replace its own model or inspect another tenant’s records.

| Control | AWS example | GCP example | Interview evidence |
| --- | --- | --- | --- |
| Workload identity | Dedicated IAM role for the workload | Workload Identity Federation for GKE | Short-lived credentials and restricted trust relationship |
| Object access | S3 prefix and bucket policy | Cloud Storage scoped resource and IAM conditions where supported | Reader cannot replace weights. Writer cannot read other tenants. |
| Encryption | KMS key policy and grants | Cloud KMS encryption and decryption permissions | Who can use a key versus who can administer it |
| Network | Private subnets, security groups and endpoints | VPC firewall policies and private connectivity | Test allowed paths and denied cross-environment access |
| Evidence | CloudTrail plus relevant data events | Cloud Audit Logs including needed Data Access logs | Confirm coverage, retention and delivery to a protected store |

## Work through an access denied error

Identify the principal used by the running application. Check the requested operation, resource, region, network path and relevant identity, resource and organization policies. Inspect encryption permissions separately. Compare denial logs with the intended trust boundary. Change only the missing permission and repeat one positive and one negative test.

For external CI, restrict federation to the expected organization, workflow, ref or protected environment. Use different roles for image publishing and runtime reads. No shared cloud admin key belongs in a pipeline variable. With Vault, distinguish authentication, policy mapping, secret lease duration, renewal and revocation. Plan for a failed renewal before a credential expires.

## Terraform review checklist

1. Confirm provider, workspace and backend. Run formatting and validation on trusted configuration. Review the plan for data loss, privilege expansion, public exposure and replacements.
2. Protect the backend and plan files. A sensitive output can still be present in serialized state. Require encryption, narrow read access, version history and a backend with locking.
3. A lock prevents overlapping writes during supported operations. It cannot reconcile manual changes. Inspect drift, discuss intended state and use reviewed imports or moved blocks for resource identity changes.
4. Apply a reviewed plan through a separate trusted job. Check health, audit evidence and service ownership afterward. Reverting code may not recover deleted data. Restore procedures require their own tests.

**Mock question.** A plan replaces a production database after refactoring modules. Pause the rollout. Compare previous state addresses, new addresses, provider changes and immutable fields. If it is an address-only rename, model the move and inspect a fresh plan. Otherwise require a tested migration and backups.

[AWS IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) · [GCP workload identities](https://docs.cloud.google.com/iam/docs/workload-identities) · [Terraform locking](https://developer.hashicorp.com/terraform/language/state/locking) · [sensitive state](https://developer.hashicorp.com/terraform/plugin/best-practices/sensitive-state)
