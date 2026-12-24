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
