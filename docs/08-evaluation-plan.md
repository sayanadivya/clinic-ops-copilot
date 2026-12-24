# 08 — Evaluation Plan

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)

40-60 golden synthetic cases; field precision/recall, missing-doc detection, citation accuracy, refusal/flag rate, cost/latency. CI regression gate.

## Metrics

- **Triage:** urgent-escalation recall first (safety), then class accuracy, draft acceptance rate.
- **Packet:** field precision/recall, citation accuracy, missing-document detection, completeness match.
- **Safety:** PII/injection flag rate, refusal rate on ambiguous cases (refusing is correct), zero unapproved exports.
- **Cost/latency** per item.

Golden cases stay synthetic. Smoke-run numbers are not product-quality claims. CI regression gate before any model/prompt change ships.
