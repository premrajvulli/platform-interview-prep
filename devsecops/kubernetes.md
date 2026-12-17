[DevSecOps index](README.md)

# 4. Kubernetes from deployment to incident

Start with a request. DNS resolves the application address, a gateway handles the route, a Service selects eligible endpoints and a pod listens on the target port. Controllers reconcile desired state in the background. A running process can still be unready.

## Read a deployment like an operator

| Component | What to inspect | Common failure |
| --- | --- | --- |
| Deployment and ReplicaSet | Desired, available and updated replicas, image digest, revision | New revision cannot become ready |
| Startup, readiness, liveness | Startup budget, dependency behavior and endpoint semantics | A slow model loads repeatedly because liveness fires too early |
| Resources and scheduling | Requests, limits, quotas, taints, placement constraints | Pending pods despite low cluster-wide utilization |
| Service and EndpointSlices | Selectors, readiness and target port | Matching labels but an incorrect listener port |
| NetworkPolicy | Ingress, egress, DNS and CNI enforcement | A default deny rule also removes necessary DNS access |
| Helm and Argo CD | Rendered resources, values, source revision and health | Reconciliation restores a faulty desired state after a manual change |

## Security review lab

Read [the example Deployment](deployment.yaml). It describes a team-provided image that must listen on 8080, support UID 10001 and implement health endpoints. Its example.invalid image reference is intentionally non-deployable. Substitute your own reviewed image digest only in a lab environment.

The pod does not need API credentials. The security context drops Linux capabilities, disallows privilege escalation, applies RuntimeDefault seccomp and runs with a read-only root. A writable temporary directory is mounted separately. Resource requests inform scheduling. Memory limits can lead to OOM termination. CPU limits may cause throttling.

Review namespaced RBAC separately from admission policy. RBAC answers who can create a workload. Admission checks the specification being requested. Secrets need access controls and encryption appropriate to the cluster. Base64 encoding provides no confidentiality.

## Read-only troubleshooting exercise

Use a disposable namespace you control. Replace the workload and namespace with a running lab example.

```bash
kubectl config current-context
kubectl -n lab get deployment,replicaset,pod,service,endpointslice
kubectl -n lab describe deployment review-api
kubectl -n lab get events --sort-by=.metadata.creationTimestamp
kubectl -n lab rollout history deployment/review-api
```

**Scenario.** The image pulls and the container listens, but users get no response. Compare Service selectors and endpoints with pod readiness. Check the readiness path against the actual service. Verify ingress and egress policy before scaling. In GitOps, revert the faulty desired revision, confirm ready endpoints return and retest the user path.

**Capacity question.** A database offers 150 application connections. Twelve replicas configured with 15 connections each can open 180. With three surge replicas and 30 connections reserved, a conservative cap is (150 − 30) / 15 = 8 per replica. Include background workers in the real calculation.

[Kubernetes security checklist](https://kubernetes.io/docs/concepts/security/application-security-checklist/) · [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
