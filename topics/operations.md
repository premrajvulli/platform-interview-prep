[Interview guide](../README.md)

# Linux, Docker and Kubernetes

Answer each question aloud, then open the notes. These are hypothetical exercises.

## 1. Nginx returns 502 after a release. What do you do first?

<details>
<summary>What a strong answer covers</summary>

Confirm user impact and when the change landed. Read the proxy error, then test the upstream from the proxy network. Compare protocol, listener port and hostname with the deployment. Roll back if impact warrants it and verify both the upstream and public path.

**Follow-up** — Why might localhost succeed on the host but fail in a container?

</details>

## 2. Disk is full but the visible files are small. Why?

<details>
<summary>What a strong answer covers</summary>

Compare filesystem usage and directory totals on the same mount. Inspect inode usage and deleted files still held open. Rotate or reopen a specific log through its owner. Verify free blocks and log continuity.

**Follow-up** — How do you distinguish byte exhaustion from inode exhaustion?

</details>

## 3. A container exits with code 137. Was it out of memory?

<details>
<summary>What a strong answer covers</summary>

137 is consistent with SIGKILL. Inspect termination metadata, kernel events, memory limits and the timeline. A force stop can produce the same exit. Then separate a leak from a batch-size peak.

**Follow-up** — Which evidence would change your diagnosis?

</details>

## 4. A pod is Running but no traffic reaches it.

<details>
<summary>What a strong answer covers</summary>

Check readiness, Service selectors and EndpointSlices. Test the listener, target port and DNS from another pod, then check policies and ingress. Inspect the last rollout before changing the Service.

**Follow-up** — What if the endpoint exists but refuses connections?

</details>

## 5. An application needs two minutes to load its model. Which probes fit?

<details>
<summary>What a strong answer covers</summary>

Use a startup probe with a budget covering measured cold starts. Readiness stays false until a representative request can be served. Liveness should detect a stuck process without restarting healthy pods during a database outage.

**Follow-up** — How would a too-aggressive liveness probe amplify an outage?

</details>

## 6. Latency rises with low CPU. Would you add replicas?

<details>
<summary>What a strong answer covers</summary>

Break latency into queue, connection pool, database and upstream time. Inspect saturation and traces before scaling. Extra replicas can exhaust a shared database connection budget.

**Follow-up** — Calculate a pool limit for 12 pods and 150 available connections.

</details>
