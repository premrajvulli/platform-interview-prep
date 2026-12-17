[DevSecOps index](README.md)

# 6. Detection and incident response

A five-minute canary has a higher error rate. Is the release broken, or did the traffic mix change? Establish impact before assigning a cause.

| Source | Question | Pitfall |
| --- | --- | --- |
| Prometheus | Did errors rise as a fraction of requests? | A rate without a denominator can mislead. |
| Grafana | Which version or zone differs from the control? | Aggregates hide low-volume failures. |
| Loki | What changed in request and dependency logs? | Raw credentials or personal data must be redacted. |
| Kubernetes events | Was there a probe, scheduling or image failure? | Events expire. Export needed evidence. |
| Falco or equivalent | Did a process violate an expected runtime rule? | A signal needs workload and deployment context. |
| Cloud audit | Which identity changed the configuration? | An unconfigured data event cannot appear in your query. |

## Read the signals

Assume the application exposes `http_requests_total` with a bounded service label and a status label. Calculate the 5xx fraction for a busy service and pair it with a minimum traffic check.

```promql
sum by (service) (rate(http_requests_total{status=~"5.."}[5m]))
/
sum by (service) (rate(http_requests_total[5m]))
```

A missing numerator time series can disappear from the result. Distinguish absent data, genuine zero errors and zero traffic. Test your alert with known inputs before relying on it. Include low-volume and missing-metric cases.

## Rehearse a production conversation

- **First five minutes.** State the user impact, incident owner and last healthy release. Pause expansion while comparing canary versus control.
- **Containment.** If the new version is implicated, route to the previous healthy digest after checking schema compatibility. For an identity incident, revoke the affected credentials and preserve evidence.
- **Verification.** Test the real user path and observe errors and latency over a useful volume. Monitor secondary effects such as queue depth and connection pressure.
- **Follow-through.** Record timeline, contributing conditions, decisions, owner and due date. Turn one failure into a regression test or a policy-as-code rule.

**Policy question.** Where would OPA fit? Normalize evidence into a stable input schema, evaluate a versioned policy at promotion or admission, log the decision and test missing fields. A policy engine cannot establish whether an untrusted scanner report is genuine.

**Reliability question.** A 99.9% time-based availability target over 30 days allows 43.2 minutes of unavailability. A request-based target uses failed requests instead. Decide which definition matches the customer experience before estimating budget consumption.
