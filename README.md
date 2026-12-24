# Clinic Ops Copilot (working name)

Portfolio-first FDE product for small clinics. **Synthetic data only — no PHI, no employer IP, no auto-submit, ever.**
Chosen by Divya 2026-12-24 as personal @sayanadivya project #2 (product end-to-end, FDE approach);
project #1 is QA-specific ai-qa-assistant.

Modules: (1) Clinic inbox triage — classify/prioritize/draft reply, urgent escalates to nurse queue. (2) Prior-auth/denial packet. Shared human approval gate, audit log, evals.

Flow: synthetic denial/prior-auth text -> cited extraction -> completeness checklist ->
draft packet letter -> **human approve/edit gate** -> export packet + audit log.

## Run (stdlib only, no installs)
```
python3 scripts/demo.py
python3 scripts/run_evals.py
python3 -m unittest discover -s tests
```
## Safety
- Synthetic cases only; PII-pattern input is flagged and blocked from export.
- No medical-necessity advice; draft is administrative, human reviewer owns submission.
- Every extracted field carries a citation (source line); missing = flagged, never invented.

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
