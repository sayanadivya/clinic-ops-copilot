# Clinic Ops Copilot (working name)

Portfolio-first FDE product for small clinics. **Synthetic data only — no PHI,
no employer IP, no auto-submit, ever.** Chosen by Divya 2026-12-24 as personal
@sayanadivya project #2 (product end-to-end, FDE approach); project #1 is the
QA-specific ai-qa-assistant. Private repo: `sayanadivya/clinic-ops-copilot`.

**Start here:** [docs/overview.html](docs/overview.html) (product landing page +
interactive synthetic demo — inbox triage, prior-auth checklist, approval/audit
mock; standalone inline CSS/JS, no external assets, open it in any browser) ·
[docs/free-stack-and-deployment-plan.md](docs/free-stack-and-deployment-plan.md)
(real product at $0: verified free tiers, Cloudflare-first plan, **no real PHI
on free tiers** — HIPAA/BAA gate before any clinic) ·
[docs/technical-architecture.md](docs/technical-architecture.md)
(deep architecture: diagrams, proposed Stage B D1 schema + REST contracts,
ADR per tool/service, zero-loose-ends security checklist; recommendations
labelled, signup/spend/publish pending Divya) ·
[docs/research-update-2026-12-24.md](docs/research-update-2026-12-24.md)
(2026-12-24 research/work summary, Monday 2026-12-28 laptop setup, open
decisions) · [SKILLS.md](SKILLS.md) (skills/workflows/agents + hard rules) ·
[AGENTS.md](AGENTS.md) (agent operating rules) ·
[CONTRIBUTING.md](CONTRIBUTING.md) · [CHANGELOG.md](CHANGELOG.md)

## Purpose — the two modules
1. **Clinic inbox triage** — classify urgent/billing/scheduling/general,
   prioritize, route (urgent escalates to nurse queue), draft reply.
2. **Prior-auth / denial packet** — synthetic denial/prior-auth text → cited
   extraction → completeness checklist → draft packet letter → **human
   approve/edit gate** → export packet + audit log.

Shared: human approval gate, SHA-256 audit log, golden evals. Problem
evidence, users, and how each module resolves each problem:
[docs/02](docs/02-user-problems-and-solutions.md). Business case:
[docs/01](docs/01-business-case.md).

## How to run (stdlib only, no installs, no key, $0)
```bash
python3 -m unittest discover -s tests   # 14 tests
python3 scripts/demo.py                 # full loop; export blocked pre-approval
python3 scripts/run_evals.py            # golden-set smoke score (not a quality claim)
```

## Repo structure
| Path | What |
|---|---|
| `src/pacopilot/` | Core: triage, extraction, checklist, pipeline, approval gate, audit, validation, evals |
| `schemas/` | JSON Schemas: case, triage, extraction, checklist, approval, audit |
| `prompts/` | Versioned prompt templates: triage/extract/draft v1 |
| `evals/golden/` | 8 prior-auth + 4 triage synthetic golden items |
| `examples/` | Synthetic denial + inbox samples |
| `tests/` | unittest suite (gate, audit, checklist, triage) |
| `scripts/` | `demo.py`, `run_evals.py` |
| `docs/` | Documents 01–10, in this repo only (below) |

## Documents (in this repo only)
1. [01 — Business case](docs/01-business-case.md)
2. [02 — User problems and solutions](docs/02-user-problems-and-solutions.md)
3. [03 — User personas and interview guide](docs/03-user-personas-and-interview-guide.md)
4. [04 — Product requirements](docs/04-product-requirements.md)
5. [05 — Architecture](docs/05-architecture.md)
6. [06 — Production readiness](docs/06-production-readiness.md)
7. [07 — Security and compliance](docs/07-security-and-compliance.md)
8. [08 — Evaluation plan](docs/08-evaluation-plan.md)
9. [09 — Demo script](docs/09-demo-script.md)
10. [10 — Decisions](docs/10-decisions.md)

Plus: [Technical architecture](docs/technical-architecture.md) ·
[Free stack & deployment plan](docs/free-stack-and-deployment-plan.md) ·
[Research update — 2026-12-24](docs/research-update-2026-12-24.md) ·
[Overview / landing + demo (HTML)](docs/overview.html)

## Safety / approval (hard rules)
- Synthetic cases only; PII-pattern input is flagged and blocked from export.
- No medical-necessity advice; draft is administrative, human reviewer owns
  submission. No auto-submit, ever.
- Every extracted field carries a citation (source line); missing = flagged,
  never invented.
- Export requires named reviewer + timestamp + complete packet.
- No deploy/spend/message/publish without Divya's approval. Keys via
  env/vault only (`.env.example` names only); never commit secrets.

## Status
Starter built 2026-12-24: both modules, shared approval gate + audit log,
14 tests passing, eval smoke runs. Landing/demo page
([docs/overview.html](docs/overview.html)) and $0 deployment plan
([docs/free-stack-and-deployment-plan.md](docs/free-stack-and-deployment-plan.md))
added 2026-12-24 — plan only: nothing deployed, published, signed up for, or
connected to any account. Snapshot pushes to the private GitHub repo; local
git history is the full record.

## Next steps
1. Week of 2026-12-28 laptop session: stack/provider decision, whether to
   publish the synthetic demo on Cloudflare Pages (free-stack plan §10),
   hours across QA + Clinic + Tiroo, record in [docs/10](docs/10-decisions.md).
2. FDE discovery: clinic user interviews using
   [docs/03](docs/03-user-personas-and-interview-guide.md) script.
3. MVP build per [docs/04](docs/04-product-requirements.md); evals before/after
   every prompt/model change ([docs/08](docs/08-evaluation-plan.md)).

## License
Private/proprietary until Divya decides (see `LICENSE`).

## Security
- [SECURITY.md](SECURITY.md) — rules: no secrets/PHI in repo or logs, human approval gate, synthetic-only on free tiers.
- [Technical architecture §11](docs/technical-architecture.md) — zero-loose-ends security checklist: closed-now items with evidence, gated items with exact trigger + owner + verification.
- [Security audit 2026-12-24](docs/security-audit-2026-12-24.md) — findings, fixes, loose ends.

## Saved concepts applied
- [Saved reels/videos concepts — considered & applied](docs/saved-concepts-applied-2026-12-24.md) — every saved reel/video concept reviewed, original adaptations only, rejected items listed.

Human language: [docs/human-language-policy.md](docs/human-language-policy.md) — mandatory labels only, plain wording elsewhere.
## Links
- Portfolio: https://sayanadivya.pages.dev
- AI QA live: https://ai-qa-assistant.pages.dev · admin: https://ai-qa-assistant.pages.dev/admin
- Clinic live: https://clinic-ops-copilot.pages.dev · admin: https://clinic-ops-copilot.pages.dev/admin
