# Research update — 2026-12-24

> **Clinic Ops Copilot docs:** [01 Business case](01-business-case.md) · [02 Problems & solutions](02-user-problems-and-solutions.md) · [03 Personas & interviews](03-user-personas-and-interview-guide.md) · [04 Product requirements](04-product-requirements.md) · [05 Architecture](05-architecture.md) · [06 Production readiness](06-production-readiness.md) · [07 Security & compliance](07-security-and-compliance.md) · [08 Evaluation plan](08-evaluation-plan.md) · [09 Demo script](09-demo-script.md) · [10 Decisions](10-decisions.md)
>
> Start here: [README](../README.md) · [SKILLS.md](../SKILLS.md)

**Date:** Thursday, 2026-12-24 · **Owner:** Divya Sayana ·
**Status:** Pre-work / portfolio-first. Synthetic data only — no PHI, no
employer IP, no auto-submit, ever. A named human approves every send/export,
and every action is written to the audit log.

## Summary of research and work (2026-12-24)

- **10 product ideas were scored** for Divya's personal @sayanadivya
  project #2 (product end-to-end, FDE approach; project #1 is the
  QA-specific ai-qa-assistant). *Note: the scored list itself is not stored
  in this repo — only the outcome below is recorded here. Do not reconstruct
  idea names or scores from memory; add the original list if Divya wants it
  preserved.*
- **Decision — combine both finalists** into one product, **Clinic Ops
  Copilot** (working name), instead of picking one:
  1. **Clinic inbox triage** — classify urgent / billing / scheduling /
     general, prioritize, route (urgent escalates to the nurse queue),
     draft a reply for human approve/edit.
  2. **Prior-auth / denial packet** — synthetic denial/prior-auth text →
     cited extraction → completeness checklist → draft packet letter →
     human approve/edit gate → export packet + audit log.
  - Shared safety system across both modules: human approval gate,
    source-line citations (missing = flagged, never invented), SHA-256
    audit log, PII/injection flags that block export, golden evals.
  - Recorded in [10 — Decisions](10-decisions.md).
- **Starter built and verified:** both modules in `src/pacopilot/`
  (triage, extraction, checklist, pipeline, approval gate, audit,
  validation, evals), JSON Schemas in `schemas/`, versioned prompts in
  `prompts/`, synthetic examples in `examples/`, and 8 prior-auth + 4
  triage golden items in `evals/golden/`. Python standard library only —
  no installs, no API key, $0.
  - **14 tests passing:** `python3 -m unittest discover -s tests`
  - Demo runs the full loop with export blocked before approval:
    `python3 scripts/demo.py`
  - Eval smoke score runs (a smoke check, not a quality claim):
    `python3 scripts/run_evals.py`
- **Documents 01–10 written in this repo only** (see the index in the
  [README](../README.md)), including:
  - [01 — Business case](01-business-case.md): small clinics (roughly
    5–50 providers), portfolio-first now, later business-model options
    labelled as estimates, MVP scope, success criteria, 30-second and
    2-minute pitches, sourced evidence with vendor surveys labelled.
  - [02 — User problems and solutions](02-user-problems-and-solutions.md):
    Problem A (inbox chaos) and Problem B (prior-auth + denials), sourced
    evidence, current workflow, how each module resolves each problem,
    before/after table, illustrative value math labelled as an estimate,
    and the value metrics to measure (north star: staff hours per resolved
    inbox item / per submitted packet, with zero safety regressions).
  - [03 — User personas and interview guide](03-user-personas-and-interview-guide.md):
    prior-auth specialist/biller, front-desk/inbox coordinator, nurse/MA,
    practice manager/owner, patient; discovery brief and a 10-question FDE
    interview script (workflow only, no PHI).
  - Plus [04 — Product requirements](04-product-requirements.md),
    [05 — Architecture](05-architecture.md),
    [06 — Production readiness](06-production-readiness.md),
    [07 — Security and compliance](07-security-and-compliance.md),
    [08 — Evaluation plan](08-evaluation-plan.md),
    [09 — Demo script](09-demo-script.md), and
    [10 — Decisions](10-decisions.md).
- **Repo status:** private repo `sayanadivya/clinic-ops-copilot`
  (snapshot pushes; local git history is the full record). Nothing
  deployed, published, spent, or connected to any account.

## Next steps

1. **Monday, 2026-12-28 laptop session** (checklist below): get the repo
   running on Divya's Surface, then make the open decisions and record
   them in [10 — Decisions](10-decisions.md).
2. **FDE discovery:** clinic user interviews using the script in
   [03 — User personas and interview guide](03-user-personas-and-interview-guide.md)
   to validate Problems A and B before building more. No PHI in
   interviews; ask about workflow, not patients.
3. **MVP build** per [04 — Product requirements](04-product-requirements.md),
   in the module order Divya chooses (see open decisions), one phase at a
   time, following the agent workflow in [SKILLS.md](../SKILLS.md).
4. **Evals before/after every prompt/model change** per
   [08 — Evaluation plan](08-evaluation-plan.md); ship only if no
   regression. Expand the golden set toward the 40–60 synthetic cases in
   the evaluation plan.
5. **Demo + case study** from [09 — Demo script](09-demo-script.md),
   synthetic data only.

## Monday 2026-12-28 laptop setup checklist

Machine: Divya's **Surface Pro 7 (model 1866), 128 GB**, being reset fresh.
Keep the initial install list minimal — **Chrome, VS Code, and Git only**
at first; add nothing else until the starter runs and Divya approves more.

- [ ] Finish the fresh reset; sign in; connect Wi-Fi; run Windows Update
      and restart until no updates remain. Check free disk space (128 GB
      total — keep the machine lean).
- [ ] Install **Google Chrome**; sign in only to the personal
      @sayanadivya GitHub account in the browser. Do not use any employer
      account, data, or IP on this project.
- [ ] Install **VS Code** (no extension pack yet — add extensions only as
      a specific need appears).
- [ ] Install **Git** (Git for Windows). In a terminal, set identity:
      `git config --global user.name "Divya Sayana"` and
      `git config --global user.email "<personal email for @sayanadivya>"`
      (use the email Divya chooses for this account; never commit secrets).
- [ ] Clone the private repo (Git will prompt for GitHub sign-in as
      @sayanadivya — complete it in the browser; do not paste a password
      or token into chat or files):
      `git clone https://github.com/sayanadivya/clinic-ops-copilot.git`
- [ ] **Verify what actually cloned:** `git -C clinic-ops-copilot log --oneline -5`
      and confirm this file exists:
      `docs/research-update-2026-12-24.md`. The repo receives snapshot
      pushes and local commits are not pushed without Divya's approval —
      if this update is missing from the clone, stop and sync it the
      approved way instead of assuming the clone is current.
- [ ] Open the folder in VS Code; read the [README](../README.md),
      [SKILLS.md](../SKILLS.md), and docs 01–04 before changing code.
- [ ] Check for Python: `py --version` (then `python --version`). The
      starter is Python standard library only, but it does need a Python
      interpreter. If none is present, that is one install beyond the
      initial Chrome/VS Code/Git list — get Divya's explicit OK, install
      Python from python.org, then continue. Do not use the Microsoft
      Store stub.
- [ ] Run the tests (expect **14 tests, OK**). On Windows use `py` if
      `python3` is not available:
      `py -m unittest discover -s tests`
      (equivalent to `python3 -m unittest discover -s tests` in the README).
- [ ] Run the demo and confirm export is blocked before approval, then
      succeeds after named-reviewer approval with an audit log:
      `py scripts/demo.py`
- [ ] Run the eval smoke score (a smoke check, not a quality claim):
      `py scripts/run_evals.py`
- [ ] Record the session outcome — machine ready, test/demo/eval results,
      and each decision below — in
      [10 — Decisions](10-decisions.md). Commit locally; push only with
      Divya's approval.

## Open decisions (Divya, week of 2026-12-28)

1. **MVP order:** build inbox triage first or prior-auth/denial packet
   first? (Both are chosen; this is sequencing only. The business case
   notes denial packets as the clearest pain/ROI wedge — a recommendation
   to weigh, not a decision.)
2. **Stack / language:** stay Python (stdlib starter → FastAPI/React
   later, per [05 — Architecture](05-architecture.md)) or switch? Which
   LLM provider/harness, free tiers first, keys via env/vault only?
3. **Demo data:** which synthetic cases headline the demo and case study?
   How far to expand the golden set (8 prior-auth + 4 triage today;
   40–60 planned) before the MVP build?
4. **Interview targets:** who can Divya actually reach — prior-auth
   specialists, front-desk staff, practice managers? Target count
   (doc 03 estimates 5–8 interviews, 30 minutes each) and timeline; what
   to do if clinic access is unavailable (simulated discovery, labelled
   as such)?
5. **Compliance boundaries:** confirm the hard lines stay — synthetic
   data only, no PHI, no employer IP, no auto-submit, no
   medical-necessity advice, human approval gate, audit log — and what,
   if anything, would ever justify revisiting them (real PHI only after
   HIPAA review/BAA, per
   [06 — Production readiness](06-production-readiness.md) and
   [07 — Security and compliance](07-security-and-compliance.md)).
   Employer side-project policy is still an open unknown.
6. **Hours split:** weekly hours across the QA project
   (ai-qa-assistant), Clinic Ops Copilot, and Tiroo — total capacity and
   the split between the three, so the 6-week plan stays realistic.
