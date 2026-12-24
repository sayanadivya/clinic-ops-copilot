# 05 — Architecture

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)

Text in -> validation flags -> cited extraction -> checklist -> draft -> human gate -> export + audit hash. Stdlib starter; FastAPI/React later. LLM behind extractor interface, synthetic only.

## Flow

Synthetic text in → validation flags (PII / injection) → cited extraction or triage classification → completeness checklist → draft → **human approval gate** → export + audit log hash.

## Components (starter, stdlib only)

- `src/pacopilot/` — validation, triage, extraction, checklist, approval gate, audit log, pipeline, evals.
- `schemas/` — JSON schemas for case, triage, extraction, checklist, approval, audit records.
- `prompts/` — versioned prompt templates (mock extraction in starter; LLM behind extractor interface later, synthetic only).
- `evals/golden/` — synthetic golden cases for prior-auth and triage.
- `scripts/demo.py`, `scripts/run_evals.py` — demo and eval smoke run, no installs.

## Later (post-MVP)

FastAPI/React front end, LLM provider behind the extractor interface, simulated EHR/fax/payer integrations. Real PHI only after HIPAA review — see [06](06-production-readiness.md) and [07](07-security-and-compliance.md).
