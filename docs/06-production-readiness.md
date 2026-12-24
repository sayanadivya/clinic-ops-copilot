# 06 — Production Readiness

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)

Auth, rate limits, logging, backup/rollback, alerts, eval regression gate, shadow rollout. No real PHI until HIPAA review, BAA, encryption, access control — out of MVP scope.

## Checklist before any real deployment

- [ ] Auth + role-based access (reviewer identity on every approval)
- [ ] Rate limits, structured logging, alerts
- [ ] Backup / rollback tested
- [ ] Eval regression gate in CI ([08](08-evaluation-plan.md))
- [ ] Shadow rollout: copilot drafts compared with what staff actually sent, before live use
- [ ] HIPAA review, BAA, encryption at rest/in transit, retention policy — required before any real PHI; out of MVP scope
- [ ] Incident path for a missed urgent message or wrong extracted field
