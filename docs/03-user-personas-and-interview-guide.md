# 03 — User Personas and Interview Guide

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)

## 1. Who has this problem (personas)

| Persona | Day in the life | Pain | What "good" looks like |
|---|---|---|---|
| **Prior-auth specialist / biller** (primary user, Module 2) | Faxes, payer portals, denial letters, checklists in head/notes | Hunting documents, retyping, missed deadlines | Packet assembled with citations; only missing items need her |
| **Front-desk / inbox coordinator** (primary user, Module 1) | Shared inbox + phones + scheduling | No priority, copy-paste replies, routing errors | Queue sorted urgent-first, draft reply ready to approve |
| **Nurse / MA** (escalation user) | Clinical questions mixed with admin | Urgent symptoms buried in admin noise | Urgent items escalated immediately with context |
| **Practice manager / owner** (buyer) | Staffing, denials, patient complaints | Labor cost, delayed care, lost revenue | Hours saved, denial rate down, audit trail |
| **Patient** (beneficiary, not user) | Waits for approval / reply | Delays, abandonment [Fact: 79%, S-PA1] | Faster answers, fewer dead ends |

---

## 2. Discovery brief

User: prior-auth specialist/biller, 5-50 provider clinic. Pain: 40 auths/week, 13h/week (AMA 2025 survey via research file). Baseline to measure in shadow rollout; no clinic access assumed.

## 3. FDE discovery: interview script for clinic users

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
