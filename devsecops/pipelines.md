[DevSecOps index](README.md)

# 1. Protect the path from a commit to a release

A pull request can change the build script itself. Treat code running before review as untrusted. The right question is which credentials, files and networks a job can reach.

| Stage | Trust decision | Evidence |
| --- | --- | --- |
| Pull request | Read-only source access. No deployment keys. Run tests in an isolated worker. | Test result and source revision |
| Main branch | Require review for pipeline configuration and build files. Rebuild the reviewed commit. | Commit, builder and digest |
| Staging | Promote the verified digest with a narrow environment-specific identity. | Health report and deployment ID |
| Production | Check protected environment approval and current desired revision. | Operator, reason, time and rollback target |

## Explain the tools

**Git.** Distinguish commit, branch and release tag. Review the exact revision and verify which commit produced the artifact. A protected branch alone cannot prevent an older pipeline from finishing last.

**GitLab CI.** A shell runner executes jobs in the host environment. Reused workspaces and access to the Docker socket can extend privileges across projects. Separate trusted release jobs from general builds, isolate runners, limit protected variables and avoid persisting secrets in caches or artifacts. Variable masking is a log control. It cannot make arbitrary job code trustworthy.

**Jenkins.** The controller coordinates jobs. Agents execute builds. Keep builds off the controller, restrict credential scope and isolate deployment agents. Treat shared library changes as release code. Avoid sharing a privileged agent across unrelated teams.

**GitHub Actions.** Declare minimal job permissions. Pin dependencies to reviewed commit SHAs and assign an owner for updates. Where supported, exchange a short-lived OIDC identity only in the trusted deployment job. Bind trust to the expected issuer, audience, repository and environment. Review the caller before granting a reusable workflow access to secrets.

**Secret detection.** Gitleaks or an equivalent pre-commit and CI check can flag candidate credentials. If a real key appears, revoke or rotate it, inspect audit records, remove exposure from artifacts and coordinate any necessary history cleanup. Deleting a line alone does not invalidate the key.

## Interview drill

Two merges start builds A and B. B finishes first. How do you prevent A from replacing it? Record the desired environment generation. Compare it before rollout, serialize environment changes and reject outdated requests. A rollback is a new authorized release pointing to an old digest. Describe what happens after a runner crashes between rollout and status reporting.

[GitLab runner security](https://docs.gitlab.com/runner/security/) · [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)
