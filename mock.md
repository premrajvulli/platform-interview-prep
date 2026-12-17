[Interview guide](README.md)

# A 45-minute platform engineering interview

**0–5 minutes.** Explain a project in three sentences. What did users need? Which part did you personally change? How did you verify it? Separate work performed in a lab from deployed changes.

**5–15 minutes.** A search API starts returning intermittent 502s after deployment. List two hypotheses. The interviewer reveals that one new replica listens on a different port. Identify the evidence, choose mitigation and define the success check. Follow up with a prevention test for the next deployment.

**15–25 minutes.** Solve the [log parsing drill](drills/README.md) without the reference. Explain memory complexity and test empty, malformed and boundary inputs.

**25–40 minutes.** Design an inference service for a queue of documents. Clarify input sizes, latency and acceptable duplicate work. Draw the synchronous and asynchronous paths. Explain ownership of the job state, GPU pressure, cancellation, a dead worker and how an operator can safely retry. Then sketch the database fields and a conditional update that prevents a stale worker from finishing a newer job.

**40–45 minutes.** Explain one disagreement over a technical decision. State the competing options, your evidence, who made the decision and what you would measure afterward.

## Score the attempt

Score each dimension 0 if missing, 1 if explained with prompting or 2 if demonstrated independently. Record the weakest answer and redo it with a different constraint.

| Dimension | Proof |
| --- | --- |
| Problem framing | Clarified scope and user impact |
| Practical diagnosis | Tied observations to decisions |
| Coding | Covered edge cases and explained complexity |
| Design | Connected architecture to storage and failure behavior |
| Ownership | Distinguished individual work from team outcomes |
