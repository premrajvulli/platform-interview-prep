[Interview guide](../README.md)

# AI infrastructure, data and reliability

Answer each question aloud, then open the notes. These are hypothetical exercises.

## 1. A GPU model loads but fails under concurrency. Why?

<details>
<summary>What a strong answer covers</summary>

Separate weight memory from runtime allocations and the attention cache. Compare token lengths, batch size, parallel requests and memory pressure. Try bounded concurrency and a smaller context before buying more GPUs.

**Follow-up** — Which signals distinguish queue delay from generation time?

</details>

## 2. Semantic search returns irrelevant answers. What would you test?

<details>
<summary>What a strong answer covers</summary>

Use labeled questions and inspect the retrieved chunks before generation. Check embedding versions, distance choice, permissions and text segmentation. Compare exact and approximate recall before tuning the model.

**Follow-up** — How would you catch an unauthorized source in the prompt?

</details>

## 3. Does drift prove that prediction accuracy dropped?

<details>
<summary>What a strong answer covers</summary>

A distribution change is a reason to investigate. Compare data quality, segment mix and seasonality. Evaluate predictions against delayed labels when available and define a human review threshold.

**Follow-up** — Which action is safe before labels arrive?

</details>

## 4. An Airflow job partially wrote rows. Can you retry?

<details>
<summary>What a strong answer covers</summary>

Inspect run ID and affected partitions. Verify the sink can deduplicate with stable business keys, upsert records or atomically replace a partition. Reconcile counts and prevent duplicate downstream events.

**Follow-up** — What happens if the job writes to a database and sends a message?

</details>

## 5. PostgreSQL has too many connections. How do you recover?

<details>
<summary>What a strong answer covers</summary>

Separate active sessions, idle transactions and pool wait time. Calculate the aggregate pool budget across replicas. Reduce avoidable fan-out, diagnose long transactions and preserve administrative capacity.

**Follow-up** — Why can increasing the connection limit make latency worse?

</details>

## 6. Should a model choose and execute its own remediation?

<details>
<summary>What a strong answer covers</summary>

Separate diagnosis from authorization. Bind actions to evidence, policy, resource identity and expiry. Validate results independently and stop on ambiguous outcomes. Demonstrate how a duplicate request is handled.

**Follow-up** — How would you handle a lost response after a remote action?

</details>
