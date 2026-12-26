# Technical upgrades
## Architecture
```mermaid
flowchart LR
 UI[Live demo] --> API[API / Functions] --> LLM[LLM]
 API --> DB[(Supabase DB)]
 API --> LOG[Structured logs]
 LOG --> ALERT[Alerts]
 API --> EVAL[Evals / golden tests]
 EVAL --> ADMIN[Admin: architecture, metrics]
```
## Implemented locally
- Evals: golden tests in evals/
- Logs: src/pacopilot/observability.py structured JSON, no PII
- DB: Supabase schema below
- Alerts: threshold alert_if()
- Monitoring: health() checks
## DB schema
```sql
create table runs(id uuid primary key, created_at timestamptz default now(), status text, score numeric);
create table audit_log(id uuid primary key, created_at timestamptz default now(), event text, actor text);
```
## Links
- Portfolio https://sayanadivya.pages.dev
- AI QA https://ai-qa-assistant.pages.dev /admin
- Clinic https://clinic-ops-copilot.pages.dev /admin
Supabase tables queue/audit_log, PostHog counts-only, PDF packet via print, alerts on pending urgent.
