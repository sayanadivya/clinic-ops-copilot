# 02 — User Problems and Solutions

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)

**How to read:** **[Fact]** = sourced evidence. **[Estimate]** = judgement or illustrative math — not measured. **[Decision]** = Divya's choice. Synthetic data only; no PHI, no employer IP, no auto-submit.

## 1. The problem, in plain words

Small clinics (roughly 5–50 providers) run on a shared inbox, a fax machine, and a few overloaded staff. Two workflows eat the day:

### Problem A — Clinic inbox chaos
Patient messages, refill requests, billing questions, scheduling, lab questions, and urgent symptoms all land in one queue. Staff read everything in arrival order, guess priority, retype replies, and route by memory. Urgent messages can sit behind routine ones. **[Estimate: workflow description from typical small-clinic ops; validate in discovery interviews — see [03](03-user-personas-and-interview-guide.md).]**

### Problem B — Prior authorization + claim denials
Before many services, staff must prove to the payer that care is covered: gather notes, codes, dates, policy criteria, fax a packet, track status, and appeal denials with more documents. It is repetitive, deadline-driven, and error-prone — one missing document restarts the clock.

**Evidence [Fact]:**
- AMA 2025 survey (1,000 physicians): average **40 prior auths per physician per week**, **13 hours/week** of physician + staff time, **40%** employ staff exclusively for prior auth, **95%** say it delays necessary care, **79%** report patient abandonment, **32%** say requests are often/always denied [S-PA1].
- MGMA / Insight Health spring 2026 (300+ practice leaders, vendor-sponsored): **64%** say fax is not integrated with EHR/PM; referrals and prior-auth/payer documents rank top-3 burdens for ~73–75%; scheduling, referral intake, and fax sorting are top automation wishes [S-PA2].
- Experian State of Claims (vendor survey): ~**40–41%** of providers report ≥10% of claims denied; **89%** say reducing denials is a 2026 priority [S-DEN1]. Secondary/vendor sources put denial rework at **$25–$181 per denial** — treat as a range, not a precise figure [S-DEN2].

**Problem statements (testable):**
1. "Our inbox has no priority — urgent and routine wait in the same line, and replies are written from scratch every time."
2. "Prior-auth packets take hours of hunting documents; missing items are found late, after denial."
3. "Denials pile up because rework is manual; some are never resubmitted." **[Estimate: validate frequency in interviews.]**
4. "We cannot hire our way out — dedicated prior-auth staff is already a fixed cost." [Fact: 40% employ dedicated staff, S-PA1]

---

## 2. Current workflow (before)

**Inbox:** Message arrives → sits in shared queue in arrival order → whoever is free opens it → reads, decides type/priority from memory → types reply or forwards → no record of why. Urgent waits behind routine. **[Estimate: typical flow, validate.]**

**Prior-auth / denial:** Order or denial letter arrives (often fax) → staff hunt chart for notes/codes/dates → check payer criteria manually → assemble packet → fax/portal submit → track in spreadsheet → denial → repeat with appeal letter written from scratch. Missing document discovered only after payer responds.

**Costs today [Fact + Estimate]:** 13 h/week/physician on prior auth [S-PA1]; dedicated staff cost for 40% of practices [S-PA1]; denial rework $25–$181 each [S-DEN2, vendor range]; delayed/abandoned care [S-PA1].

---

## 3. The product: how it resolves each problem

**Clinic Ops Copilot = two modules, one shared safety system** [Decision: Divya combined both, 2026-12-24].

### Module 1 — Inbox triage
Synthetic message in → classify (urgent / billing / scheduling / general) → priority + routing (urgent → nurse queue) → draft reply → **human approves/edits** → send + audit log.
- Resolves Problem A: urgent no longer waits in line; routine replies start from a draft, not a blank page; routing is consistent, not memory-based.

### Module 2 — Prior-auth / denial packet
Synthetic fax/denial text in → cited extraction (patient/service/codes/dates, each field linked to source line) → completeness checklist (missing documents flagged) → draft packet/appeal letter → **human approves/edits** → export packet + audit log. **No auto-submit, ever.**
- Resolves Problem B: hunting becomes checking; missing items surface before submission; every field is traceable to its source, so the reviewer verifies instead of retyping.

### Shared safety system (the differentiator)
- **Human approval gate:** nothing sends/submits without a named reviewer + timestamp.
- **Citations:** every extracted field cites its source line; missing = flagged, never invented.
- **Audit log:** hash-chained record of inputs, drafts, edits, approvals.
- **PII/injection flags:** suspicious input blocks export.
- **Synthetic-only demo:** portfolio version uses invented cases; zero PHI.

---

## 4. Before / after

| Step | Before | After (copilot) |
|---|---|---|
| Inbox order | Arrival order | Priority order, urgent escalated |
| Reply writing | From scratch | Draft → approve/edit |
| Packet assembly | Hunt + retype | Extract with citations → verify |
| Missing documents | Found after denial | Flagged by checklist before submit |
| Denial appeal | Letter from scratch | Draft from denial + evidence |
| Accountability | Memory / spreadsheet | Audit log, named approver |

**Illustrative value math [Estimate, not a promise]:** If a clinic spends 13 h/week/physician on prior auth [Fact, S-PA1] and the copilot removes even 30% of hunting/retyping time, that is ~4 h/week/physician returned. At a blended $30/h staff cost [Estimate], ~$120/week/physician, ~$6k/year/physician — before counting fewer denials or faster care. Validate every input in discovery; do not quote as ROI until measured in a shadow pilot.

---

## 5. Value metrics (what we would measure)

**North star:** staff hours per resolved inbox item / per submitted packet, with zero safety regressions.

- Time-to-first-response (urgent vs routine), urgent-escalation recall (must be ~100%; a miss is the worst failure)
- Draft acceptance rate (approved as-is vs edited), edit distance
- Packet completeness at first submit; denial rate; appeal turnaround
- Extraction precision/recall + citation accuracy on golden eval set
- Cost + latency per item; refusal rate on ambiguous cases (refusing is correct behavior)
- Shadow-mode agreement: copilot draft vs what staff actually sent

---

## Sources

- [S-PA1] AMA prior-auth survey (2025, reported 2026): https://www.ama-assn.org/press-center/ama-press-releases/ama-survey-prior-authorization-reform-pledge-falls-short-physicians
- [S-PA2] Insight Health AI / MGMA fax & workflow statistics 2026 (vendor-sponsored): https://www.insighthealth.ai/blog/healthcare-fax-automation-2026-statistics-trends
- [S-DEN1] Experian Health, State of Claims 2026 (vendor survey): https://www.experian.com/content/dam/noindex/na/us/healthcare/state-of-claims-2026.pdf
- [S-DEN2] Secondary denial-cost compilations (vendor ranges): https://lab21healthcare.com/guides/medical-claim-denial-statistics/

*Unknowns flagged:* real clinic access for discovery, baseline hours at any specific clinic, employer side-project policy, Divya's total weekly capacity across QA + Clinic Ops + Tiroo. Vendor surveys are labelled; do not quote as neutral census data.
