# Decision · Give the choice a specific name

## Context

Who needs what? State the workload, constraints, assumptions and the one requirement that matters most.

| Criterion | Option A | Option B |
| --- | --- | --- |
| Correctness under failure | | |
| Latency and cost | | |
| Operational effort | | |
| Reversibility | | |

## Choose and defend

I choose ___ because ___. The downside is ___. A reason to change my mind would be ___.

## Verification

| Requirement | Mechanism | How I will test it | Evidence or open gap |
| --- | --- | --- | --- |
| Example — an old approval cannot authorize a revised proposal | Match proposal version in a conditional update | Approve version 1 after creating version 2 | Expected rejection, test still to run |

## Rollout and recovery

Describe the first small release, what to monitor, when to stop and how to restore the previous behavior. Mark assumptions, local demonstrations and actual measurements clearly.
