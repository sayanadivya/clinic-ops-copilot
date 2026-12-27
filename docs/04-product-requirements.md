# 04 — Product Requirements


**Status:** MVP requirements, 2026-12-24. Synthetic data only — no PHI, no employer IP, no auto-submit, ever. Problem evidence: 02. Users: 03.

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
- **Acceptance:** extraction precision/recall + citation accuracy on golden evals (08); export blocked without named reviewer, timestamp, and complete packet.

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

## How a clinic connects its inbox

Today this is a synthetic demo, so no real inbox is connected. In a real pilot, the clinic connects its shared inbox (Gmail, Outlook, or its EHR inbox) with secure OAuth sign-in — no password is shared. The copilot reads new messages, triages them into the queue, and drafts replies or packets with evidence. Nothing is sent or submitted until a human approves it. Access can be revoked by the clinic at any time, and every action is written to the audit log.

## Best way for a small clinic to use it

Web app + SSO sign-in + inbox connect. Staff sign in with Google or Microsoft, connect the shared Gmail/Outlook/EHR inbox once, then work the queue in the web app and approve every send. A browser extension beside the EHR is a later, on-demand option.
