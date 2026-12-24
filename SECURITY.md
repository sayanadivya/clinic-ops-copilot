# Security Policy

Private repo. Synthetic/demo data only until Divya explicitly approves a
production phase. No secrets, passwords, tokens, PHI/PII, employer data, or
family photos in code, docs, logs, prompts, or commits — env/vault only
(see `.env.example`, names only).

## Rules
- Human approval gate before any publish/export/deploy/merge. No auto-submit.
- Validate input; treat LLM/user text as untrusted (prompt-injection flags).
- Never log payloads, prompts, or identifiers — log ids, counts, hashes only.
- No new dependency without review (license, maintenance, supply chain).
- Free tiers: assume prompts may be reviewed/trained on; synthetic only.
- If a secret is ever committed: rotate it first, then purge history — tell Divya.

## Reporting
Tell Divya directly. Do not open a public issue with sensitive detail.
Audit: `docs/security-audit-2026-12-24.md`.

## Zero-loose-ends checklist

Every security item for this project is tracked in
`docs/technical-architecture.md` §11 as either **closed now** (with
verification evidence) or **gated** (exact trigger + owner +
verification method). No item is left as a vague loose end; a change that
adds a security surface adds its checklist row in the same change.
