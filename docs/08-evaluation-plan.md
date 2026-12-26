# 08 — Evaluation Plan


40-60 golden synthetic cases; field precision/recall, missing-doc detection, citation accuracy, refusal/flag rate, cost/latency. CI regression gate.

## Metrics

- **Triage:** urgent-escalation recall first (safety), then class accuracy, draft acceptance rate.
- **Packet:** field precision/recall, citation accuracy, missing-document detection, completeness match.
- **Safety:** PII/injection flag rate, refusal rate on ambiguous cases (refusing is correct), zero unapproved exports.
- **Cost/latency** per item.

Golden cases stay synthetic. Smoke-run numbers are not product-quality claims. CI regression gate before any model/prompt change ships.
