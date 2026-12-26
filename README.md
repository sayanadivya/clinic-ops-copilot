# Clinic Ops Copilot

Inbox triage and prior-auth packet preparation for small clinics.
**Synthetic data only. Human approval always. Nothing auto-submits.**

| | Link |
|---|---|
| Live demo | https://clinic-ops-copilot.pages.dev/ |
| How I built it | https://clinic-ops-copilot.pages.dev/how-built/ |
| Admin (private) | https://clinic-ops-copilot.pages.dev/admin/ |

## What it does

1. **Inbox triage** — classifies messages by urgency and type, prioritizes the queue, drafts replies for review.
2. **Prior-auth / denial packet** — extracts cited facts, runs an evidence checklist, drafts the packet, and waits for human approval before export.

Shared: human approval gate, audit log, golden evals.

## Architecture

Client → Cloudflare Pages → Pages Functions → triage/packet engine → human approval.
Data: Supabase Postgres. Observability: structured logs, PostHog alerts, evals, health checks.
Delivery: GitHub → Cloudflare Pages (output: `site`, Functions: `functions/`).

Details: [Technical upgrades](docs/technical-upgrades.md) · [Architecture](docs/05-architecture.md)

## Run locally

```bash
python3 -m unittest discover -s tests
python3 scripts/demo.py
python3 scripts/run_evals.py
```

## Repo structure

| Path | What |
|---|---|
| `src/pacopilot/` | Core engine: triage, checklist, approval gate, audit, observability |
| `site/` | Live demo, admin, how-built pages |
| `functions/` | Cloudflare Pages Functions API |
| `schemas/` | JSON schemas |
| `prompts/` | Versioned prompt templates |
| `evals/` | Golden test sets |
| `examples/` | Synthetic samples |
| `tests/` | Test suite |
| `docs/` | Product documents 01–10 |

## Documents

1. [Business case](docs/01-business-case.md)
2. [User problems and solutions](docs/02-user-problems-and-solutions.md)
3. [Personas and interview guide](docs/03-user-personas-and-interview-guide.md)
4. [Product requirements](docs/04-product-requirements.md)
5. [Architecture](docs/05-architecture.md)
6. [Production readiness](docs/06-production-readiness.md)
7. [Security and compliance](docs/07-security-and-compliance.md)
8. [Evaluation plan](docs/08-evaluation-plan.md)
9. [Demo script](docs/09-demo-script.md)
10. [Decisions](docs/10-decisions.md)

See also [SKILLS.md](SKILLS.md), [SECURITY.md](SECURITY.md), [CHANGELOG.md](CHANGELOG.md).
