# Clinic Ops Copilot — Business Case

**Date:** 2026-12-24 · **Owner:** Divya Sayana · **Status:** Portfolio-first FDE product, synthetic data only
**One line:** A human-gated copilot for small clinics that triages the clinic inbox and builds prior-auth / denial packets — so staff spend time on patients, not paperwork.

**How to read:** **[Fact]** = sourced evidence (citations at end, from `fde-product-ideas.md` research). **[Estimate]** = judgement, target, or illustrative math — not measured. **[Decision]** = Divya's choice. No real PHI, no employer IP, no auto-submit, ever.

---

## 1. The problem, in plain words

Small clinics (roughly 5–50 providers) run on a shared inbox, a fax machine, and a few overloaded staff. Two workflows eat the day:

### Problem A — Clinic inbox chaos
Patient messages, refill requests, billing questions, scheduling, lab questions, and urgent symptoms all land in one queue. Staff read everything in arrival order, guess priority, retype replies, and route by memory. Urgent messages can sit behind routine ones. **[Estimate: workflow description from typical small-clinic ops; validate in discovery interviews — see §9.]**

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

## 2. Who has this problem (personas)

| Persona | Day in the life | Pain | What "good" looks like |
|---|---|---|---|
| **Prior-auth specialist / biller** (primary user, Module 2) | Faxes, payer portals, denial letters, checklists in head/notes | Hunting documents, retyping, missed deadlines | Packet assembled with citations; only missing items need her |
| **Front-desk / inbox coordinator** (primary user, Module 1) | Shared inbox + phones + scheduling | No priority, copy-paste replies, routing errors | Queue sorted urgent-first, draft reply ready to approve |
| **Nurse / MA** (escalation user) | Clinical questions mixed with admin | Urgent symptoms buried in admin noise | Urgent items escalated immediately with context |
| **Practice manager / owner** (buyer) | Staffing, denials, patient complaints | Labor cost, delayed care, lost revenue | Hours saved, denial rate down, audit trail |
| **Patient** (beneficiary, not user) | Waits for approval / reply | Delays, abandonment [Fact: 79%, S-PA1] | Faster answers, fewer dead ends |

---

## 3. Current workflow (before)

**Inbox:** Message arrives → sits in shared queue in arrival order → whoever is free opens it → reads, decides type/priority from memory → types reply or forwards → no record of why. Urgent waits behind routine. **[Estimate: typical flow, validate.]**

**Prior-auth / denial:** Order or denial letter arrives (often fax) → staff hunt chart for notes/codes/dates → check payer criteria manually → assemble packet → fax/portal submit → track in spreadsheet → denial → repeat with appeal letter written from scratch. Missing document discovered only after payer responds.

**Costs today [Fact + Estimate]:** 13 h/week/physician on prior auth [S-PA1]; dedicated staff cost for 40% of practices [S-PA1]; denial rework $25–$181 each [S-DEN2, vendor range]; delayed/abandoned care [S-PA1].

---

## 4. The product: how it resolves each problem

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

## 5. Before / after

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

## 6. Value metrics (what we would measure)

**North star:** staff hours per resolved inbox item / per submitted packet, with zero safety regressions.

- Time-to-first-response (urgent vs routine), urgent-escalation recall (must be ~100%; a miss is the worst failure)
- Draft acceptance rate (approved as-is vs edited), edit distance
- Packet completeness at first submit; denial rate; appeal turnaround
- Extraction precision/recall + citation accuracy on golden eval set
- Cost + latency per item; refusal rate on ambiguous cases (refusing is correct behavior)
- Shadow-mode agreement: copilot draft vs what staff actually sent

---

## 7. Business model (later — portfolio first)

**Now [Decision]:** portfolio/FDE artifact, $0 spend, synthetic data, no selling.
**Later options [Estimate]:** per-provider SaaS subscription for small clinics; per-packet pricing for denial packets as wedge; bundled inbox + prior-auth (same buyer, same gate/audit system). Wedge = small clinics underserved by enterprise tools; denial packets first because pain + ROI are clearest. Market is crowded [Estimate] — differentiation is human-gated trust, citations, and small-clinic workflow fit, not raw AI.

---

## 8. MVP scope

**In:** synthetic inbox triage (4 classes, priority, routing, draft), synthetic prior-auth/denial packet (cited extraction, checklist, draft letter), shared approval gate + audit log, golden evals, demo + case study.
**Out:** real PHI, EHR/fax/payer integrations (simulated), auto-submit, medical-necessity advice, voice, billing-code assignment decisions.
**Starter status [Fact, 2026-12-24]:** local repo built, 53 files, 14 tests passing, demo + eval scripts run, synthetic only.

---

## 9. FDE discovery: interview script for clinic users

Goal: validate problems before building more. Talk to prior-auth specialists, front-desk staff, practice managers. No PHI in interviews; ask about workflow, not patients. **[Estimate: 30 min each, 5–8 interviews to see patterns.]**

**Opening (2 min):** "I'm building a portfolio tool for small-clinic paperwork. I'm not selling anything. I want to understand your actual day. No patient details, please — just workflow."

**Problem validation:**
1. Walk me through yesterday's inbox / prior-auth queue. What came in, in what order?
2. How do you decide what's urgent? Tell me about a time something urgent waited.
3. How many prior auths / denials does your team touch in a week? How long does one packet take, start to finish?
4. Where do documents hide? What is most often missing?
5. What happens after a denial? Who writes the appeal, from what?
6. What have you tried — templates, spreadsheets, software? What broke?
7. If you got 4 hours back each week, what would you do with them?
8. What would make you distrust an AI draft? What proof would you need?
9. Who would have to approve a tool like this? What would they ask?
10. What does a bad day look like? What does a good day look like?

**Closing:** "If I show you a synthetic demo in two weeks, what would you need to see to say 'this would help'?" + ask for one introduction.

**Listen for:** exact words for pain (use them in pitch), baseline hours, denial frequency, fax vs portal mix, approval authority, trust requirements. **Red flags:** "we have no time to try anything," EHR lock-in, no owner for workflow change.

---

## 10. Risks & compliance

- **HIPAA/PHI:** real deployment needs BAA, encryption, access controls, retention policy. MVP avoids this entirely with synthetic data — label clearly, never demo with real cases.
- **Clinical safety:** triage misclassification can delay urgent care. Mitigation: urgent-recall-first evals, confidence thresholds, human gate, nurse escalation, never auto-send.
- **Hallucinated fields/codes:** mitigation: citations per field, missing-flagged-never-invented, reviewer owns submission, no medical-necessity advice.
- **Payer policy copyright:** synthetic/short excerpts only in portfolio version.
- **Employer IP:** build only from public knowledge + synthetic cases; no HealthStream data, code, or workflows.
- **Adoption:** staff trust and workflow fit beat model quality; shadow mode before live use.

---

## 11. Success criteria

**Portfolio (6 weeks) [Estimate]:** deployed synthetic demo, golden eval suite with regression gate, before/after case study, discovery notes from ≥3 clinic conversations (or simulated discovery if access is unavailable — labelled as such), demo script that survives FDE interview questions.
**Product (later):** shadow pilot in one clinic, measured hours/packet reduction, urgent recall maintained, draft acceptance >50% [Estimate target], zero unapproved sends.

---

## 12. Pitches

**30 seconds:** "Small clinics drown in inbox messages and prior-auth paperwork — doctors average 40 prior auths a week, 13 hours of staff time. Clinic Ops Copilot triages the inbox urgent-first and builds prior-auth packets with every field cited to its source. Staff approve everything; nothing auto-sends. It gives hours back without giving up control."

**2 minutes:** Problem (40 auths/week, 13 h/week, 95% say care is delayed [S-PA1]; fax not integrated for 64% [S-PA2]; denials a top priority [S-DEN1]) → users (prior-auth specialist, front desk, practice manager) → product (two modules, one approval/audit system, citations, checklist, drafts) → safety (human gate, synthetic demo, no auto-submit, audit log) → value (hours returned, completeness at first submit, urgent recall) → why me (healthcare SDET: I test systems where a missed field harms people; evals and gates are the product, not an afterthought) → ask (discovery conversation / shadow pilot feedback).

---

## Sources
- [S-PA1] AMA prior-auth survey (2025, reported 2026): https://www.ama-assn.org/press-center/ama-press-releases/ama-survey-prior-authorization-reform-pledge-falls-short-physicians
- [S-PA2] Insight Health AI / MGMA fax & workflow statistics 2026 (vendor-sponsored): https://www.insighthealth.ai/blog/healthcare-fax-automation-2026-statistics-trends
- [S-DEN1] Experian Health, State of Claims 2026 (vendor survey): https://www.experian.com/content/dam/noindex/na/us/healthcare/state-of-claims-2026.pdf
- [S-DEN2] Secondary denial-cost compilations (vendor ranges): https://lab21healthcare.com/guides/medical-claim-denial-statistics/

*Unknowns flagged:* real clinic access for discovery, baseline hours at any specific clinic, employer side-project policy, Divya's total weekly capacity across QA + Clinic Ops + Tiroo. Vendor surveys are labelled; do not quote as neutral census data.
