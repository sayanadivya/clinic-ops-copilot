# SKILLS.md — Clinic Ops Copilot skills, workflows, and agents

How work gets done in this repo. Problem-solving FDE product: documents live
in this repo only, named 01–10 (see README). Portfolio-first; synthetic data
only. Agent operating rules: `AGENTS.md`. Contribution rules:
`CONTRIBUTING.md`.

## Hard rules (every skill, every agent)
- **Synthetic data only — no PHI, ever.** PII-pattern input is flagged and
  blocked from export. No real patient/clinic/employer data anywhere.
- No employer IP; never access HSTM/CloudCME. Original code/content only.
- **No auto-submit.** Drafts are administrative; a named human reviewer owns
  every submission. Export blocked without reviewer + timestamp + complete
  packet.
- No medical-necessity advice. Every extracted field carries a citation
  (source line); missing = flagged, never invented.
- Human gates: no auto-merge, deploy, spend, message, or publish without
  Divya's approval. Free tiers first; keys via env/vault only.
- **No real PHI on free tiers.** Free hosting/model/email/monitoring is for the
  synthetic demo only; a real clinic pilot clears the HIPAA/BAA gate in
  `docs/free-stack-and-deployment-plan.md` §3 first. Analytics/monitoring/
  email never receive case text.

## Core skills / workflows
| Skill | What it does | Where |
|---|---|---|
| Inbox triage | Classify urgent/billing/scheduling/general, priority, routing (urgent → nurse queue), draft reply | `src/pacopilot/triage.py`, `prompts/triage-v1.md`, `schemas/triage.schema.json` |
| Cited extraction | Extract prior-auth/denial fields with source-line citations | `src/pacopilot/extraction.py`, `prompts/extract-v1.md`, `schemas/extraction.schema.json` |
| Completeness checklist | Flag missing packet items, never invent | `src/pacopilot/checklist.py`, `schemas/checklist.schema.json` |
| Draft packet letter | Administrative draft for human edit/approve | `src/pacopilot/pipeline.py`, `prompts/draft-v1.md` |
| Human approval gate | Named reviewer + timestamp required; PII/injection flags block approval | `src/pacopilot/approval.py`, `schemas/approval.schema.json` |
| Audit log | SHA-256 chained entries for every action | `src/pacopilot/audit.py`, `schemas/audit.schema.json` |
| Validation | PII/injection scanning on all input | `src/pacopilot/validation.py` |
| Golden evals | 8 prior-auth + 4 triage synthetic items; smoke scoring | `evals/golden/`, `src/pacopilot/evals.py`, `scripts/run_evals.py` |
| Demo | Full loop; export blocked pre-approval, packet after | `scripts/demo.py`, `examples/` |
| Landing + interactive demo | Product page; browser-side synthetic triage + prior-auth checklist, approval/audit mock, PII block; standalone, no external assets | `docs/overview.html` |
| Free-stack deployment | $0 synthetic-demo hosting plan (Cloudflare-first), verified free tiers, no-PHI/HIPAA-BAA gate, guardrails, Monday publish steps | `docs/free-stack-and-deployment-plan.md` |
| Technical architecture | Deep design: diagrams, proposed Stage B D1 schema + REST contracts, ADR per tool/service, dev standards, no-PHI observability, zero-loose-ends security checklist (§11); FACT/RECOMMENDATION/DECISION PENDING DIVYA | `docs/technical-architecture.md` |
| Tests | Gate, audit, checklist, triage routing | `tests/test_core.py`, `tests/test_triage.py` |

## Agent workflow (FDE build loop)
1. Read docs 01–04 (business case → user problems/solutions →
   personas/interview guide → requirements) before coding a feature.
   Discovery first: validate problem with clinic users using doc 03 script.
2. One phase at a time, small reviewable change, reuse existing helpers,
   no new dependency without asking.
3. Evals before/after any prompt/model change; ship only if no regression.
   Eval smoke numbers are not quality claims.
4. Verify before claiming done: run tests/demo/evals, attach proof.
5. Log decisions in `docs/10-decisions.md`; production/security/compliance
   in docs 06–07; demo from `docs/09-demo-script.md`.

## How to run
```bash
python3 -m unittest discover -s tests   # 14 tests
python3 scripts/demo.py                 # full loop, synthetic only
python3 scripts/run_evals.py            # golden-set smoke score
```
Python standard library only. No installs, no key, $0.

## Status & next steps
- Starter built 2026-12-24: both modules, shared approval gate + audit log,
  14 tests passing. Private repo: sayanadivya/clinic-ops-copilot
  (snapshot pushes). Nothing deployed/published.
- Research/work summary, Monday 2026-12-28 laptop setup checklist, and
  open decisions: [docs/research-update-2026-12-24.md](docs/research-update-2026-12-24.md);
  product landing + interactive synthetic demo: [docs/overview.html](docs/overview.html);
  $0 deployment plan: [docs/free-stack-and-deployment-plan.md](docs/free-stack-and-deployment-plan.md).
- Next: Divya decisions week of 2026-12-28 (stack/provider, publish synthetic
  demo on Cloudflare Pages or not, hours across QA + Clinic + Tiroo,
  discovery interviews), then MVP build per doc 04.
- Success = auditable packet/triage loop a clinic reviewer trusts; metrics
  in `docs/02-user-problems-and-solutions.md`.

## Security
- [SECURITY.md](SECURITY.md) — rules: no secrets/PHI in repo or logs, human approval gate, synthetic-only on free tiers.
- Zero loose ends: every security item is closed-now-with-evidence or gated with exact trigger + owner + verification in `docs/technical-architecture.md` §11; new surface = new checklist row in the same change, or it does not merge.
- [Security audit 2026-12-24](docs/security-audit-2026-12-24.md) — findings, fixes, loose ends.

## Saved concepts rule
- Before adding a feature/format from a saved reel/video, check `docs/saved-concepts-applied-2026-12-24.md`: adapt the pattern originally, never copy text/art/code/UI, keep approval gate + synthetic/public-data rules.

Human language: [docs/human-language-policy.md](docs/human-language-policy.md) — mandatory labels only, plain wording elsewhere.


## Current flow
Inbox -> All/Urgent/Packets queue -> prior-auth/denial/patient packet -> checklist per item -> doctor approval queue -> audit log. Architecture: Cloudflare Pages/Functions, triage/packet engine, Supabase, PostHog, logs/evals/alerts/monitoring.
