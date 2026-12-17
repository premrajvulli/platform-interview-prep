# Interview practice

For the first week, explain one action in 90 seconds. Build up to the full timings below. These are practice budgets. Ask the interviewer about format and priorities before starting.

## HLD · 45 minutes

| Time | What to say or draw |
| --- | --- |
| 0–5 | Who uses it? Which two operations matter? What is out of scope? |
| 5–10 | Estimate peak traffic or storage, state assumptions and choose one quality target. |
| 10–15 | Show a request, an error, the key stored record and who can change it. |
| 15–25 | Draw the simplest working version. Trace one write and one read. |
| 25–35 | Pick a risky requirement. Compare two designs using the same criteria. Show a failure and recovery. |
| 35–42 | Discuss cost, access control, monitoring and safe rollout where relevant. |
| 42–45 | Summarize the decision, remaining risk and the first measurement you would take. |

## LLD · 40 minutes

| Time | What to say or write |
| --- | --- |
| 0–5 | Give one example with inputs and expected output. Ask about invalid inputs. |
| 5–12 | State one rule that must always hold. Decide which object or function protects it. |
| 12–20 | Define method signatures, data structures, state transitions and errors. |
| 20–32 | Implement a small path end to end. Run or trace it. |
| 32–38 | Test normal, boundary and failure cases. Explain complexity and concurrent access if relevant. |
| 38–40 | Handle a change request. Explain what stayed stable. |

## A weekly score you can act on

Give each row 0 for missing, 1 for a claim, 2 for a concrete example or evidence. This is a personal practice scale. Keep HLD and LLD scores separate. Repair one weak row each week.

| Skill | HLD evidence | LLD evidence |
| --- | --- | --- |
| Scope | Two operations and a measurable target | Input and output examples |
| Structure | Request path and data owner | Methods with clear responsibilities |
| Correctness | A consistency or access rule | A protected invariant |
| Failure handling | Timeline and recovery | Passing edge-case test |
| Judgement | Alternative and revisit condition | Simpler option and change request |

**Practice prompt for a partner or AI**

> Interview me on my current problem. Ask one question at a time. Let me finish before giving feedback. Ask for one alternative, change one requirement and challenge one failure assumption. Withhold the solution until I try. Then score the five rows above using evidence from my answer and ask me to redo the weakest part.

## How to defend a choice

“I need ___ under ___ conditions. I considered ___ and ___. I chose ___ because ___. It costs us ___. If ___ happens, we will ___. I would verify this with ___.”

Example for a shortener with frequently disabled links — “I would begin with indexed reads from the authoritative database because a disabled link must stop working immediately on subsequent lookups. A cache with a 60-second lifetime could still serve an old entry. If a peak-load test misses our p95 target, I’d investigate query time and connection waits, then test alternatives that preserve the revocation rule.”

## Just-in-time reading

Open only the reference that answers the question blocking your attempt. Close it and redraw the idea from memory.

- [C4 container diagrams](https://c4model.com/diagrams/container) for deciding which applications and data stores belong in an HLD.
- [PostgreSQL multicolumn indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html) for the owner-and-time query on Day 18.
- [AWS on retries and jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) for the notification worker on Day 32.
