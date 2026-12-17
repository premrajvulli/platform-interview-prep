[Interview guide](../README.md)

# Cloud, CI/CD and security

Answer each question aloud, then open the notes. These are hypothetical exercises.

## 1. Design an AWS path for a public API and private database.

<details>
<summary>What a strong answer covers</summary>

Place a public load balancer in multiple zones. Run app instances in private subnets. Restrict database traffic to the application tier. Use workload identities, health checks and a tested recovery path.

**Follow-up** — Which outbound calls require private endpoints or egress?

</details>

## 2. Terraform proposes replacing a database. What next?

<details>
<summary>What a strong answer covers</summary>

Pause the apply. Confirm workspace, provider version and resource address. Compare configuration and state with the real object. Investigate immutable attributes and moved resources. Require a tested restore and reviewed plan before any replacement.

**Follow-up** — When is a moved block appropriate?

</details>

## 3. How would you roll back a deployment with a schema change?

<details>
<summary>What a strong answer covers</summary>

Expand first with compatible nullable fields. Deploy dual-compatible code, backfill in bounded batches and verify reads. Keep the old schema until the rollback window closes. Then remove obsolete fields in a later release.

**Follow-up** — What if old clients keep writing the original field?

</details>

## 4. What is the difference between SAST, SCA and DAST?

<details>
<summary>What a strong answer covers</summary>

Static analysis inspects source or compiled artifacts. Composition analysis inventories dependencies and known risks. Dynamic checks exercise a running test environment. Define ownership, severity thresholds and exception expiry.

**Follow-up** — How do you handle a critical finding with no upstream patch?

</details>

## 5. How do you prevent stale pipelines from replacing newer releases?

<details>
<summary>What a strong answer covers</summary>

Promote an immutable artifact by digest. Serialize environment changes, check the intended revision just before rollout and keep an audited override for rollback. A build finishing later does not make it newer.

**Follow-up** — Where would you check deployment health?

</details>

## 6. Is CORS an API authorization control?

<details>
<summary>What a strong answer covers</summary>

Browsers enforce cross-origin access rules. A direct client can still call the service. Authenticate callers and authorize each resource in the API. Keep allowed origins explicit when credentials are involved.

**Follow-up** — Which layer should answer a preflight request?

</details>
