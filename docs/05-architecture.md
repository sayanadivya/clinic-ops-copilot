# 05 — Architecture


**Deep reference:** Technical architecture —
component/data-flow/sequence diagrams, current model, proposed Stage B D1
schema (SQL), proposed REST API contracts, ADR table per tool/service, dev
standards, no-PHI logging/observability, zero-loose-ends security checklist,
deployment stages A/B/C, scaling/compliance triggers, failure modes.
Labels there: **FACT / RECOMMENDATION / DECISION PENDING DIVYA**.
Free-tier limits: free-stack-and-deployment-plan.md only.

## Flow

Synthetic text in → validation flags (PII / injection / missing synthetic
label) → cited extraction or triage classification → completeness checklist
→ draft → **human approval gate** (named reviewer + timestamp + no flags +
complete packet) → export + hash-only audit. No auto-submit, ever.

## Components (starter, stdlib only) — Stage A [FACT]

- `src/pacopilot/` — validation, triage, extraction, checklist, approval
 gate, audit log (SHA-256, payload hashed never stored), pipeline, evals.
 14 tests passing; synthetic only; $0; nothing deployed/published.
- `schemas/` — JSON schemas for case, triage, extraction, checklist,
 approval, audit records (loose today; tightening gated in
 technical-architecture §11 S-15).
- `prompts/` — versioned prompt templates (mock extraction in starter; LLM
 behind extractor interface later, synthetic only).
- `evals/golden/` — 8 prior-auth + 4 triage synthetic golden cases.
- `scripts/demo.py`, `scripts/run_evals.py` — demo (export blocked
 pre-approval) and eval smoke run, no installs.
- `docs/overview.html` — standalone landing + interactive synthetic demo,
 no external assets.

## Recommended Stage B (public synthetic demo) — pending Divya

Cloudflare Pages (static-first) + Pages Functions (TypeScript, thin
`/api/v1`) + Cloudflare D1 only for approved shared state (waitlist, saved
synthetic cases); deterministic mock/rules engine default and fallback,
Groq optional behind it (synthetic only, server-side key); PostHog
counts-only, Sentry scrubbed, Resend waitlist-only. Rejected: Vercel Hobby
(non-commercial), GitHub Pages as product home; Netlify is backup only.
Python stdlib core stays as reference implementation + evals (not FastAPI
for Stage B). Full rationale/reversibility: technical-architecture §0, §7.
**Signup/spend/publish are DECISION PENDING DIVYA** — nothing is connected.

## Stage C (real clinic) — gated

No PHI schema or vendor chosen. Real PHI only after the HIPAA/BAA gate
(BAAs, security review, clinic agreement, clinical safety, legal/insurance,
Divya-approved budget): free-stack §3, technical-architecture §5.4/§13.3,
docs 06 and 07.
**No real PHI on free tiers, ever.**


## Current flow
Inbox -> All/Urgent/Packets queue -> prior-auth/denial/patient packet -> checklist per item -> doctor approval queue -> audit log. Architecture: Cloudflare Pages/Functions, triage/packet engine, Supabase, PostHog, logs/evals/alerts/monitoring.

## Inbox design

Shared inbox → triage queue (urgent first) → open message (patient, summary, evidence links) → packet/reply draft → checklist → human approve → send + audit log.
