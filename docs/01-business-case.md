# 01 — Business Case

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)

**Date:** 2026-12-24 · **Owner:** Divya Sayana · **Status:** Portfolio-first FDE product, synthetic data only
**One line:** A human-gated copilot for small clinics that triages the clinic inbox and builds prior-auth / denial packets — so staff spend time on patients, not paperwork.

**How to read:** **[Fact]** = sourced evidence (citations in [02](02-user-problems-and-solutions.md)). **[Estimate]** = judgement, target, or illustrative math — not measured. **[Decision]** = Divya's choice. No real PHI, no employer IP, no auto-submit, ever.

## Executive summary

Small clinics (roughly 5–50 providers) lose staff hours to two workflows: an unprioritised shared inbox, and prior-auth / denial paperwork. Evidence, problem statements, and how each module resolves them: [02 — User problems and solutions](02-user-problems-and-solutions.md). Who the users are and how to interview them: [03 — User personas and interview guide](03-user-personas-and-interview-guide.md).

**Product:** Clinic Ops Copilot = (1) inbox triage, (2) prior-auth/denial packet builder, one shared safety system (human approval gate, citations, audit log). Requirements: [04](04-product-requirements.md).

## Business model (later — portfolio first)

**Now [Decision]:** portfolio/FDE artifact, $0 spend, synthetic data, no selling.
**Later options [Estimate]:** per-provider SaaS subscription for small clinics; per-packet pricing for denial packets as wedge; bundled inbox + prior-auth (same buyer, same gate/audit system). Wedge = small clinics underserved by enterprise tools; denial packets first because pain + ROI are clearest. Market is crowded [Estimate] — differentiation is human-gated trust, citations, and small-clinic workflow fit, not raw AI.

---

## MVP scope

**In:** synthetic inbox triage (4 classes, priority, routing, draft), synthetic prior-auth/denial packet (cited extraction, checklist, draft letter), shared approval gate + audit log, golden evals, demo + case study.
**Out:** real PHI, EHR/fax/payer integrations (simulated), auto-submit, medical-necessity advice, voice, billing-code assignment decisions.
**Starter status [Fact, 2026-12-24]:** local repo built, 53 files, 14 tests passing, demo + eval scripts run, synthetic only.

---

## Success criteria

**Portfolio (6 weeks) [Estimate]:** deployed synthetic demo, golden eval suite with regression gate, before/after case study, discovery notes from ≥3 clinic conversations (or simulated discovery if access is unavailable — labelled as such), demo script that survives FDE interview questions.
**Product (later):** shadow pilot in one clinic, measured hours/packet reduction, urgent recall maintained, draft acceptance >50% [Estimate target], zero unapproved sends.

---

## Pitches

**30 seconds:** "Small clinics drown in inbox messages and prior-auth paperwork — doctors average 40 prior auths a week, 13 hours of staff time. Clinic Ops Copilot triages the inbox urgent-first and builds prior-auth packets with every field cited to its source. Staff approve everything; nothing auto-sends. It gives hours back without giving up control."

**2 minutes:** Problem (40 auths/week, 13 h/week, 95% say care is delayed [S-PA1]; fax not integrated for 64% [S-PA2]; denials a top priority [S-DEN1]) → users (prior-auth specialist, front desk, practice manager) → product (two modules, one approval/audit system, citations, checklist, drafts) → safety (human gate, synthetic demo, no auto-submit, audit log) → value (hours returned, completeness at first submit, urgent recall) → why me (healthcare SDET: I test systems where a missed field harms people; evals and gates are the product, not an afterthought) → ask (discovery conversation / shadow pilot feedback).

---

## Sources

- [S-PA1] AMA prior-auth survey (2025, reported 2026): https://www.ama-assn.org/press-center/ama-press-releases/ama-survey-prior-authorization-reform-pledge-falls-short-physicians
- [S-PA2] Insight Health AI / MGMA fax & workflow statistics 2026 (vendor-sponsored): https://www.insighthealth.ai/blog/healthcare-fax-automation-2026-statistics-trends
- [S-DEN1] Experian Health, State of Claims 2026 (vendor survey): https://www.experian.com/content/dam/noindex/na/us/healthcare/state-of-claims-2026.pdf
- [S-DEN2] Secondary denial-cost compilations (vendor ranges): https://lab21healthcare.com/guides/medical-claim-denial-statistics/

*Unknowns flagged:* real clinic access for discovery, baseline hours at any specific clinic, employer side-project policy, Divya's total weekly capacity across QA + Clinic Ops + Tiroo. Vendor surveys are labelled; do not quote as neutral census data.
