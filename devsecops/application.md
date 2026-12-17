[DevSecOps index](README.md)

# 2. Choose the right application test

| Method | What it inspects | Example tools | What it cannot establish alone |
| --- | --- | --- | --- |
| SAST | Source, bytecode and program flow | Fortify, SonarQube | Which branch actually runs in production |
| SCA | Components, versions, licenses and advisory matches | Black Duck, OWASP Dependency-Check, Xray | Whether a specific vulnerable function is reachable |
| API contract review | An OpenAPI description, authentication requirements and schema | 42Crunch, schema linters | Correct authorization inside every endpoint |
| DAST | A running application in a permitted test environment | OWASP ZAP | Coverage of endpoints and identities the test never reaches |

## Walk through a finding

A scanner reports a vulnerable library in an API. First identify the release digest and package path. Determine whether the package is bundled, a build dependency or an OS layer. Check upstream and distribution advisories for backports. Look for a patched version and the application owner. A severity label is one input alongside exposure, reachability and available mitigations.

1. Reproduce the dependency tree on the reviewed revision. Identify the direct dependency that introduced it.
2. Update the direct dependency or supported base image. Avoid forcing an incompatible transitive version.
3. Rebuild, run contract tests and regenerate the scan for the resulting digest.
4. Attach before and after evidence. If a fix is unavailable, document the owner, compensating control, expiration and review date.

## Think about authentication

A green dynamic report may mean the test reached only a login page. Use an approved staging environment, synthetic accounts and explicitly scoped test data. Record endpoint and role coverage. Prefer contract and authorization unit tests for the access rules you own. A passive baseline check observes returned responses and still generates requests through crawling. Do not treat it as a complete security assessment.

## Questions to rehearse

**Why did the source scan pass while the image scan failed?** The image includes the base OS, installed utilities and the resolved application packages. Check the reported layer and version.

**How would you reduce noise?** Deduplicate by component and affected artifact, validate disputed matches, time-limit suppressions and track recurring issues by owner. Retest when the dependency graph changes.

**What should block promotion?** A confirmed secret, failure to produce required evidence or a release outside agreed policy. Give a concrete example of an exception that expires. Avoid implying every organization uses the same severity threshold.

[ZAP baseline scope](https://www.zaproxy.org/docs/docker/baseline-scan/)
