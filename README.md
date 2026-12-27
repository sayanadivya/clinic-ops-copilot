# Clinic Ops Copilot

Inbox triage and prior-auth packet preparation for small clinics.
**Synthetic data only. Human approval always. Nothing auto-submits.**

| | Link |
|---|---|
| Live demo | https://clinic-ops-copilot.pages.dev/ |
| How I built it | https://clinic-ops-copilot.pages.dev/how-built/ |
| Admin (private) | https://clinic-ops-copilot.pages.dev/admin/ |

## The MVP loop

1. **Inbox triage** — classifies messages by urgency and type, prioritizes the queue, drafts replies for review.
2. **Prior-auth / denial packet** — extracts cited facts, runs an evidence checklist, drafts the packet, and waits for human approval before export.

Shared: human approval gate, audit log, golden evals.

## Architecture

```mermaid
flowchart LR
 U[User] --> CF[Cloudflare Pages]
 CF --> FN[Pages Functions]
 FN --> EN[Triage / packet engine]
 EN --> HA[Human approval]
 FN --> DB[(Supabase)]
 FN --> PH[PostHog alerts]
```
Data: Supabase Postgres. Observability: structured logs, PostHog alerts, evals, health checks.
Delivery: GitHub → Cloudflare Pages (output: `site`, Functions: `functions/`).

Details: Technical upgrades · Architecture

## What runs today (no installs, no key, $0)

```bash
python3 -m unittest discover -s tests
python3 scripts/demo.py
python3 scripts/run_evals.py
```

## Repo map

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

## Documents (in this repo only)

1. Business case
2. User problems and solutions
3. Personas and interview guide
4. Product requirements
5. Architecture
6. Production readiness
7. Security and compliance
8. Evaluation plan
9. Demo script
10. Decisions

See also SKILLS.md, SECURITY.md, CHANGELOG.md.

## Stack decision

| Layer | Choice |
|---|---|
| Hosting | Cloudflare Pages |
| API | Pages Functions |
| Database | Supabase Postgres |
| Analytics / alerts | PostHog |
| Logs | Structured JSON, no PII |
| Evals | Golden tests |
| Monitoring | Health checks |

## Setup status

- Live demo, admin, and how-built pages deployed on Cloudflare Pages from GitHub.
- Admin password gated. Synthetic data only.

## Safety rules

- No real patient data in the demo.
- Human approval before any export.
- Secrets only in environment variables, never in code.

## License

See [LICENSE](LICENSE).

## Security

See SECURITY.md.

## Links

- Portfolio: https://sayanadivya.pages.dev/
- Live demo: https://clinic-ops-copilot.pages.dev/
- How I built it: https://clinic-ops-copilot.pages.dev/how-built/

Next steps after triage: prior-auth packet download, denial appeal draft, patient reply draft, doctor approval queue with audit log. Synthetic data only, human approval before sending.
Queue filters All/Urgent/Packets, checklist isolation per item, reset clears state, audit log.


## Current flow
Inbox -> All/Urgent/Packets queue -> prior-auth/denial/patient packet -> checklist per item -> doctor approval queue -> audit log. Architecture: Cloudflare Pages/Functions, triage/packet engine, Supabase, PostHog, logs/evals/alerts/monitoring.

RAG: answers from product docs with sources; Clinic retrieves policy/evidence for packets.
