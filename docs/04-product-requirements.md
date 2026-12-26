# 04 — Product Requirements

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)

**Status:** MVP requirements, 2026-12-24. Synthetic data only — no PHI, no employer IP, no auto-submit, ever. Problem evidence: [02](02-user-problems-and-solutions.md). Users: [03](03-user-personas-and-interview-guide.md).

## 1. Scope

**In:** synthetic inbox triage (4 classes, priority, routing, draft), synthetic prior-auth/denial packet (cited extraction, checklist, draft letter), shared approval gate + audit log, golden evals, demo + case study.
**Out:** real PHI, EHR/fax/payer integrations (simulated), auto-submit, medical-necessity advice, voice, billing-code assignment decisions.
**Starter status [Fact, 2026-12-24]:** local repo built, 53 files, 14 tests passing, demo + eval scripts run, synthetic only.

---

## 2. Module 1 — Clinic inbox triage

- **Input:** one synthetic inbox message (text).
- **Classify** into urgent / billing / scheduling / general, with priority and routing; urgent escalates to nurse queue.
- **Draft** a reply for human approve/edit. Nothing sends without a named reviewer + timestamp.
- **Acceptance:** urgent-escalation recall is the top safety metric (a missed urgent is the worst failure); ambiguous cases are flagged, not guessed.

## 3. Module 2 — Prior-auth / denial packet

- **Input:** synthetic prior-auth or denial text.
- **Extract** fields (service, codes, dates, payer, reason) with a citation to the source line for every field; missing = flagged, never invented.
- **Checklist:** completeness check flags missing documents before submission.
- **Draft** packet / appeal letter for human approve/edit; export only after approval. **No auto-submit.**
- **Acceptance:** extraction precision/recall + citation accuracy on golden evals ([08](08-evaluation-plan.md)); export blocked without named reviewer, timestamp, and complete packet.

## 4. Shared safety system (both modules)

- Human approval gate on every send/export; audit log (hash-chained) of inputs, drafts, edits, approvals.
- PII-pattern and prompt-injection flags block export.
- No medical-necessity advice; drafts are administrative, the human reviewer owns submission.

## 5. Success metrics

**North star:** staff hours per resolved inbox item / per submitted packet, with zero safety regressions.

- Time-to-first-response (urgent vs routine), urgent-escalation recall (must be ~100%; a miss is the worst failure)
- Draft acceptance rate (approved as-is vs edited), edit distance
- Packet completeness at first submit; denial rate; appeal turnaround
- Extraction precision/recall + citation accuracy on golden eval set
- Cost + latency per item; refusal rate on ambiguous cases (refusing is correct behavior)
- Shadow-mode agreement: copilot draft vs what staff actually sent

---

## 6. Out of scope (MVP)

Real PHI, EHR/fax/payer integrations (simulated only), auto-submit, voice, billing-code assignment decisions, medical-necessity advice.


## Current flow
Inbox -> All/Urgent/Packets queue -> prior-auth/denial/patient packet -> checklist per item -> doctor approval queue -> audit log. Architecture: Cloudflare Pages/Functions, triage/packet engine, Supabase, PostHog, logs/evals/alerts/monitoring.
