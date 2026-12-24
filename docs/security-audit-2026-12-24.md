# Security Audit — 2026-12-24 (clinic-ops-copilot)

Scope: tracked files (60), secrets scan, .gitignore/.env.example, logging/
audit, approval gate, injection/PII flags, HTML XSS, dependencies, license,
GitHub visibility. No secret values reproduced here.

## Verified good
- GitHub `sayanadivya/clinic-ops-copilot`: **private=true** (2026-12-24).
- Secrets scan clean; `.env.example` names only. SSN-pattern hit is a
  synthetic test fixture. Dependencies: none (stdlib only). License private.
- Approval gate: named reviewer + timestamp, flags block approval,
  incomplete packet blocks, export refuses unapproved. No auto-submit.
- `docs/overview.html`: textContent rendering, innerHTML only to clear;
  PII-pattern block in demo; no external assets/fetch/storage.

## Findings
- MEDIUM (fixed): `audit_entry` stored the full payload — PHI would land in
  audit logs in a real deployment. Now hash-only (event, ts, sha256).
- LOW (fixed): .gitignore was minimal (no .env.*, keys, credentials,
  node/backups). Strengthened to match sibling repos.
- MEDIUM (accepted, synthetic-only): extraction citations echo source lines
  and triage draft echoes up to 120 chars of input. Required for citation/
  draft UX; safe only because data is synthetic. Before real clinics:
  HIPAA/BAA gate, PHI redaction, auth, encryption, retention policy —
  never real PHI on free tiers (see free-stack plan).
- LOW: PII/injection regexes are flags, not proof; human gate decides.

## Loose ends
- GitHub secret scanning/Dependabot/branch protection when plan allows.
- Real-clinic phase needs compliance review before any patient data.
