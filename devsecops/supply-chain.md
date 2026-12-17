[DevSecOps index](README.md)

# 3. Follow one image digest

Build once and promote the same content. A tag helps people find an image. A digest identifies the content being reviewed. Record both the source commit and the exact platform image or multi-architecture index being approved.

## A defensible build

1. Use a small supported runtime base and an isolated build stage. Copy only required outputs. Exclude credentials, version-control internals and local environments from the build context.
2. Run as a non-root user. Give the application a writable scratch location only if needed. Avoid delivering build compilers and package caches in the runtime layer.
3. Produce a software bill of materials (SBOM) with a tool such as Syft. An SBOM lists components. A scanner compares inventory to advisory data. Neither alone establishes who built the image.
4. Use Trivy or Xray to review the resulting image. Retain scanner version, database freshness, component path, severity and fix status. Repeat after new advisories appear.
5. Use a trusted builder to sign and attest the digest. Verify the expected signing identity and issuer, build provenance, source revision and policy before promotion. A signature from an arbitrary valid identity is insufficient.

## What each failure means

| Observation | Interpretation | Next action |
| --- | --- | --- |
| No scan report | Unknown state | Hold promotion and repair evidence collection |
| Correct signature, wrong builder | Trust boundary failed | Reject the artifact and investigate the build identity |
| Report refers to another digest | Different content was evaluated | Evaluate the requested digest |
| Accepted exception expired | Risk needs renewed review | Stop the release until remediated or reapproved |

## Local exercise

Inspect [the synthetic release drill](../drills/gate.py). It models evidence as trusted fields to focus on policy decisions. It cannot verify a real signature. Describe the adapter that would take verified registry metadata and produce those fields. Keep the adapter outside pull-request-controlled code.

**Interview follow-up.** A signed artifact has a newly disclosed flaw after release. Use its SBOM to locate affected versions, classify exposure, rebuild and deploy a replacement, then monitor the old digest until it disappears. A signature remains valid even when an advisory changes.

[Trivy configuration scanning](https://trivy.dev/docs/latest/scanner/misconfiguration/) · [Sigstore verification](https://docs.sigstore.dev/cosign/verifying/verify/)
