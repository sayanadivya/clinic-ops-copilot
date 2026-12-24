# 10 — Decisions

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)

2026-12-24 Divya chose prior-auth copilot. Language/stack ADR pending Monday. Private repo first.
2026-12-24 Divya combined clinic inbox triage + prior-auth packet into one Clinic Ops Copilot.
- 2026-12-24 Documents live in this repo only, numbered 01–10 (business case → decisions); README links to each.

## Saved-concepts pass (2026-12-24)
- See `saved-concepts-applied-2026-12-24.md` in this folder. Pending Divya: harness/provider, demo openness, build-in-public cadence. No installs/signups from saved reels without license/terms check + approval.

## Technical architecture deepening (2026-12-24)

- Added `technical-architecture.md`: FACT / RECOMMENDATION / DECISION
  PENDING DIVYA labels; component + data-flow + sequence Mermaid diagrams;
  current model; proposed Stage B D1 schema SQL (synthetic cases, triage,
  extractions, checklists, approvals, hash-chained audit, waitlist,
  idempotency); Stage C notes with **no PHI schema until BAA**; proposed
  REST contracts (triage, prior-auth, approve, export, health, waitlist;
  errors/auth/rate-limit/idempotency, synthetic-only guard); ADR table per
  tool/service with alternatives/cost/free limits from the free-stack doc
  only; dev standards; no-PHI logging/observability; deployment stages
  A/B/C; scaling/compliance triggers; failure modes.
- tim's recommended picks (Divya: "Make bestest decision Tim") — **not yet
  Divya-approved; signup/spend/publish/real-clinic remain gated**:
  Cloudflare Pages + Pages Functions (TypeScript) + D1-when-needed (not
  Supabase for Stage B); mock/rules default with Groq optional behind it;
  Python stdlib core retained (not FastAPI for Stage B); PostHog
  counts-only after first share; Sentry scrubbed when Functions exist;
  Resend waitlist-only; Vercel Hobby and GitHub Pages rejected as product
  home, Netlify backup only; anonymous public demo, Cloudflare Access only
  if an admin view is approved; hash-chained hash-only audit.
- Zero-loose-ends security checklist (technical-architecture §11): S-01…
  S-13 closed now with evidence (secret scan, .gitignore, SECURITY.md,
  hash-only audit, PII flags block approval, synthetic-only guard, no-PHI
  logging/analytics/email rules); S-14…S-35 gated, each with exact trigger
  + owner (Divya/tim/system) + verification method. No vague loose ends.
- Pending Divya (technical-architecture §16): stack approval, publish
  timing/audience + custom domain, waitlist yes/no, Groq toggle timing,
  analytics/monitoring timing, account recovery access, hours split.
