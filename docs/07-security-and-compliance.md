# 07 — Security and Compliance

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)

Synthetic only, PII-pattern blocking, prompt-injection flags, no auto-submit, audit log, secrets in env names only, no employer IP/data.

## Risks & compliance

- **HIPAA/PHI:** real deployment needs BAA, encryption, access controls, retention policy. MVP avoids this entirely with synthetic data — label clearly, never demo with real cases.
- **Clinical safety:** triage misclassification can delay urgent care. Mitigation: urgent-recall-first evals, confidence thresholds, human gate, nurse escalation, never auto-send.
- **Hallucinated fields/codes:** mitigation: citations per field, missing-flagged-never-invented, reviewer owns submission, no medical-necessity advice.
- **Payer policy copyright:** synthetic/short excerpts only in portfolio version.
- **Employer IP:** build only from public knowledge + synthetic cases; no HealthStream data, code, or workflows.
- **Adoption:** staff trust and workflow fit beat model quality; shadow mode before live use.

---
