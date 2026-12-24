# 09 — Demo Script

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)

1 synthetic denial 2 cited extraction 3 checklist gaps 4 draft 5 export blocked 6 approve 7 packet + audit.

## Full walkthrough (synthetic data only)

1. **Problem (30s):** pitch from [01 — Business case](01-business-case.md).
2. **Inbox triage:** synthetic urgent message → classified urgent, routed to nurse queue, draft reply → approve.
3. **Prior-auth packet:** synthetic denial → cited extraction (click a field, see its source line) → checklist flags a missing document → draft letter.
4. **Safety gate:** try export before approval → blocked. Approve as named reviewer → packet + audit log exported.
5. **Evals:** run golden eval suite; show urgent recall + citation accuracy.
6. **Close:** what shadow-mode pilot would measure ([02](02-user-problems-and-solutions.md) value metrics).
