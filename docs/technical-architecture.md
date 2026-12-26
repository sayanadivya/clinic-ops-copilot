# Technical Architecture — Clinic Ops Copilot

> **Status:** architecture deepening written 2026-12-24. Plan and
> recommendation only. Nothing in this document signs up for a service,
> spends money, publishes a page, connects an account, or touches a real
> clinic. Each of those is a **DECISION PENDING DIVYA** / gate below.
> **Hard rules that govern everything here:** synthetic data only; **no PHI
> on free tiers, ever**; HIPAA/BAA gate before any real clinic; named human
> approval before any export/send; **no auto-submit, ever**; audit is
> hash-only (payloads are hashed, never stored in the audit log).
>
> Related: [05 Architecture](05-architecture.md) (short version) ·
> [Free stack & deployment plan](free-stack-and-deployment-plan.md) (the
> **only** source for free-tier limits/costs cited here) ·
> [06 Production readiness](06-production-readiness.md) ·
> [07 Security & compliance](07-security-and-compliance.md) ·
> [08 Evaluation plan](08-evaluation-plan.md) ·
> [10 Decisions](10-decisions.md) · [SECURITY.md](../SECURITY.md) ·
> [Overview / demo](overview.html)

## How to read this document

- **[FACT]** — true of the repo or verified in the free-stack plan today.
  Free-tier limits are quoted **only** from
  [free-stack-and-deployment-plan.md](free-stack-and-deployment-plan.md)
  (verified against official provider pages, December 2026); they are not
  re-researched here and must be re-checked on the day of any signup.
- **[RECOMMENDATION]** — tim's single best decision, per Divya's
  "Make bestest decision Tim" instruction. One clear pick per question,
  with rationale and reversibility. A recommendation is **not** an approval
  to sign up, spend, publish, or contact a clinic.
- **[DECISION PENDING DIVYA]** — only Divya can close this. Where tim has a
  recommendation, it is stated so Divya can approve or change it in one
  word; until she does, the gated action does not happen.

---

## 0. The recommended decisions (one pick each)

| # | Question | **[RECOMMENDATION] — the pick** | Why (short) | Reversibility | Gate |
|---|---|---|---|---|---|
| D1 | Stage B host | **Cloudflare Pages** (static-first) | Only assessed free tier that is generous, commercially usable, and hard-capped (free-stack §2.1) | High — one self-contained HTML file moves hosts in an afternoon | **DECISION PENDING DIVYA**: account signup + publishing |
| D2 | Stage B API | **Cloudflare Pages Functions** (TypeScript), thin, only when shared state is needed | Same free Workers allowance, co-located with the site (free-stack §2.2); no separate server to run | High — REST contract in §6 is host-neutral | Pending Divya (with D1) |
| D3 | Stage B database | **None at first; Cloudflare D1** when waitlist / saved synthetic cases are approved. **Not Supabase** for Stage B | Browser-only demo cannot break on a paused DB; D1 pairs with Functions. Supabase free projects pause after inactivity and carry no HIPAA claim on free (free-stack §2.3) | High — schema in §5 is plain SQLite-shaped SQL; export is a dump | Pending Divya (named need first) |
| D4 | AI provider | **Deterministic mock/rules engine is the default and the fallback. Groq optional**, server-side key, synthetic prompts only, behind the same interface | Demo must work with AI off; Groq free tier is rate-limited and can refuse mid-demo (free-stack §2.4) | High — provider sits behind one interface; removing it returns to mock | Pending Divya (signup + terms) |
| D5 | Language | **TypeScript for Stage B edge/UI; Python stdlib core stays** as the reference implementation + evals. **Not FastAPI** for Stage B | Functions run TypeScript natively; a FastAPI service would need a second host/process for zero demo benefit. Python core remains the tested source of truth for rules | Medium — rules are small and golden-tested; parity tests (§9) keep TS honest | Pending Divya (stack decision, week of 2026-12-28) |
| D6 | Analytics | **PostHog, counts only, added only after the demo link is first shared** + plain-English notice. Autocapture/session-replay off | 1M events/month free (free-stack §2.5); risk is content leakage, not volume — so event names + counts only, never free text | High — delete snippet + project | Pending Divya (signup) |
| D7 | Error monitoring | **Sentry, scrubbed, added when Pages Functions exist** (nothing server-side to monitor before then) | 5k errors/month free (free-stack §2.5); send error type + stack, never user text | High — remove SDK/config | Pending Divya (signup) |
| D8 | Email | **Resend, waitlist notifications only**, only if the waitlist is approved. Never case content | 3,000 emails/month free (free-stack §2.5); needs a domain we own for SPF/DKIM | High — templates are trivial; list lives in D1 | Pending Divya (signup + domain) |
| D9 | Rejected hosts | **Vercel Hobby: rejected** (non-commercial terms). **GitHub Pages: rejected as product home** (not for commercial SaaS; forces public repo). **Netlify: backup only** (300 credits/month hard stop, one small pool). HF Spaces: optional ML-showcase mirror, not the product home | Terms, not capacity, are the binding constraint (free-stack §2.1) | n/a — Netlify backup keeps D1 reversible | — |
| D10 | Auth (Stage B) | **No login for the public synthetic demo. Cloudflare Access** only if an admin/saved-cases view is approved; demo accounts only | No clinic staff accounts, no PHI behind any Stage B login (free-stack §7) | High | Pending Divya (only if admin view wanted) |
| D11 | Audit | **Hash-chained, hash-only audit events** (`prev_hash` → `entry_hash`, payload hash, no payload) in D1 for Stage B; browser mock stays labelled a mock | Extends today's hash-only `audit.py` **[FACT]** with tamper-evidence; nothing sensitive to leak | High — append-only table, exportable | With D3 |
| D12 | Stage C (real clinic) | **No PHI schema, no PHI vendor, no pilot until the HIPAA/BAA gate clears** (free-stack §3, §5.4 here) | No free tier assessed carries a BAA **[FACT, free-stack §3]** | n/a — this is the gate itself | **DECISION PENDING DIVYA** + legal/clinic agreement + budget |

**[FACT]** Today the product is Stage A only: a local Python-stdlib core, a
standalone browser demo, 14 passing tests, $0, nothing deployed, published,
signed up for, or connected (README "Status").

---

## 1. Product shape the architecture must serve

**[FACT]** Two modules, one shared safety system (README, doc 04):

1. **Clinic inbox triage** — classify urgent / billing / scheduling /
   general, prioritize, route (urgent → nurse queue), draft reply for human
   approve/edit. Nothing sends without a named reviewer + timestamp.
2. **Prior-auth / denial packet** — synthetic denial/prior-auth text →
   cited extraction → completeness checklist → draft packet letter →
   **human approve/edit gate** → export packet + audit log. No auto-submit.

Shared: validation flags (PII patterns, prompt injection, missing synthetic
label), human approval gate, SHA-256 hash-only audit, golden evals.
Out of scope for the MVP **[FACT, doc 04]**: real PHI, EHR/fax/payer
integrations (simulated only), auto-submit, medical-necessity advice,
voice, billing-code assignment decisions.

Architectural consequences **[RECOMMENDATION]**:

- The **approval gate and validation flags are core domain logic**, not UI
  decoration. Every transport (CLI demo, browser demo, future API) must go
  through them; there is no code path from input to export/send that skips
  them. This is already true in the Python core **[FACT]** and is a contract
  requirement for the Stage B API (§6).
- **Citations are data, not prose.** Every extracted field carries
  `value + citation`; missing is `null` + flagged, never invented
  **[FACT]** in `extraction.py`. Any LLM extractor must return the same
  shape and pass the same citation checks (§9, doc 08).
- **Synthetic-only is enforced in code, not just labelled.** Missing
  synthetic label and PII patterns produce flags that block approval
  **[FACT]** in `validation.py` / `approval.py`. The Stage B API adds a
  server-side synthetic-only guard (§6.5) because browser checks alone are
  bypassable.

---

## 2. Current system (Stage A) — facts

### 2.1 Components

| Component | Path | **[FACT]** what it does today |
|---|---|---|
| Validation | `src/pacopilot/validation.py` | `flags(text)` → `pii:ssn` / `pii:phone` / `pii:email` regex hits, `prompt_injection`, `missing_synthetic_label` (text must contain "SYNTHETIC") |
| Triage | `src/pacopilot/triage.py` | Regex rules → `category` (`urgent_clinical` / `billing_priorauth` / `scheduling` / `general`), `priority` (`P0` urgent, `P2` billing, `P3` otherwise), `route_to` (`nurse_queue` for P0, else `front_desk`), draft reply, `status: draft` |
| Extraction | `src/pacopilot/extraction.py` | Regex field extraction (`payer`, `service`, `cpt`, `icd10`, `denial_reason`, `deadline`, `member_id` — member IDs only match `SYN-[0-9]+`); each field `{value, citation: "line N: …"}` or `{null, null}` |
| Checklist | `src/pacopilot/checklist.py` | Required docs `clinical_notes`, `order`, `eligibility_check`, `payer_policy_excerpt`; returns `missing_fields`, `missing_docs`, `complete`, `score` (0–100) |
| Pipeline | `src/pacopilot/pipeline.py` | `run_case(text, attached)` → flags + extraction + checklist + administrative draft letter (only if payer + service present; missing codes render as `MISSING`, never invented) + `status: draft` |
| Approval gate | `src/pacopilot/approval.py` | `approve()` raises unless named reviewer + timestamp + **no flags** + complete checklist; `export_packet()` raises unless `status == approved` |
| Audit | `src/pacopilot/audit.py` | `audit_entry(event, payload, ts)` → `{event, ts, sha256}` where the payload is hashed with SHA-256 and **never stored** (hash-only) |
| Evals | `src/pacopilot/evals.py`, `evals/golden/` | 8 prior-auth + 4 triage synthetic golden items; field-recall / completeness smoke scoring (not a quality claim) |
| Schemas | `schemas/*.schema.json` | JSON Schemas for case, triage, extraction, checklist, approval, audit — **loose today** (see §2.3) |
| Prompts | `prompts/{triage,extract,draft}-v1.md` | Versioned prompt templates; mock extraction in the starter, LLM behind the extractor interface later, synthetic only |
| Demo / evals scripts | `scripts/demo.py`, `scripts/run_evals.py` | Full loop with export blocked pre-approval; golden-set smoke score. Stdlib only, no installs, no key, $0 |
| Landing + demo | `docs/overview.html` | Standalone inline CSS/JS, no external assets; browser-side synthetic triage + prior-auth checklist, approval/audit mock, PII block; labelled synthetic/no-PHI |
| Tests | `tests/test_core.py`, `tests/test_triage.py` | **14 tests**, stdlib `unittest`: cited extraction, completeness, export blocked pre-approval, approve→export, incomplete approval blocked, PII/injection/missing-label flags, draft-never-invents, 4 triage routings |

### 2.2 Current data flow

```mermaid
flowchart LR
    IN["Synthetic text in<br/>(examples/, golden cases,<br/>browser demo presets)"]
    VAL["validation.flags()<br/>PII / injection /<br/>synthetic-label"]
    TRI["triage.triage()<br/>category · priority ·<br/>route · draft reply"]
    EXT["extraction.extract()<br/>value + line citation<br/>per field"]
    CHK["checklist.checklist()<br/>missing fields/docs<br/>complete? score"]
    DRF["pipeline draft letter<br/>MISSING, never invented"]
    GATE{"approval.approve()<br/>named reviewer + timestamp<br/>+ no flags + complete?"}
    EXP["export_packet()<br/>packet + checklist<br/>+ approval"]
    AUD["audit.audit_entry()<br/>SHA-256 of payload<br/>payload never stored"]
    BLOCK["Blocked: ValueError<br/>nothing exports/sends"]

    IN --> VAL
    VAL --> TRI
    VAL --> EXT --> CHK --> DRF --> GATE
    GATE -- yes --> EXP
    GATE -- no --> BLOCK
    EXP --> AUD
    BLOCK --> AUD
```

**[FACT]** There is no server, database, account, or network call in Stage
A. State lives in process memory / the browser tab and resets on reload —
for a synthetic demo that is a feature (free-stack §2.3).

### 2.3 Honest limitations of the starter (facts, with their gates)

These are known, named, and each has an exact closing trigger in the
zero-loose-ends checklist (§11). None is a vague "later".

| # | **[FACT]** limitation today | Risk if ignored | Closed by (trigger) |
|---|---|---|---|
| L1 | `triage()` does not itself call `validation.flags()`; the browser demo blocks PII, and the prior-auth pipeline flags + blocks approval, but a direct Python `triage()` call returns a draft (echoing up to 120 chars of input) without flags | A future API wrapping `triage()` naively could draft from PII-pattern input | §11 item S-14: before any Stage B endpoint or public demo publish, whichever first — add flags to triage output, stop echoing input in the draft, add tests |
| L2 | JSON Schemas are loose: most properties are untyped (`{}`) and `additionalProperties: true` | Contract drift between Python core, TS edge, and any LLM extractor | §11 S-15: tighten schemas + validate in tests before the §6 API contract is frozen |
| L3 | Audit entries are hash-only but **not yet hash-chained** (no `prev_hash`); the browser audit is a labelled mock | Tamper-evidence is weaker than the Stage B design (§5.3) | §11 S-16: chain implemented with the D1 audit table (D11); Python `audit_entry` gains `prev_hash` in the same change |
| L4 | PII detection is three regexes (SSN, phone, email) + injection phrases + synthetic-label check; it is a guardrail, not a de-identification engine | Novel PII formats could pass the flag check | §11 S-17: expand patterns + negative tests before public publish; Stage C never relies on this (BAA gate instead) |
| L5 | Triage/extraction are deterministic rules; golden set is small (8 + 4) and smoke-scored | No quality claim is supportable yet (doc 08) | Eval expansion is a product task (doc 08), gated before any live-AI toggle (D4) or clinic conversation |
| L6 | No persistence, auth, rate limiting, or deployment exists | Nothing to attack — and nothing shared yet | Stage B design in §4–§6; each control gated in §11 |

---

## 3. Target architecture by stage

### 3.1 Stage A — local (now) **[FACT]**

Repo only: Python stdlib core + tests + evals + `docs/overview.html`.
Synthetic only, $0, no accounts. Done and verified (14 tests).

### 3.2 Stage B — public synthetic demo **[RECOMMENDATION]**

Static-first on Cloudflare Pages; optional thin Pages Functions API + D1
only for approved shared state (waitlist, saved synthetic cases); optional
Groq live-AI behind the mock; scrubbed Sentry/PostHog/Resend only under
the §10 rules. Synthetic only, labelled on every screen, $0 hard caps.
**Gate to enter: DECISION PENDING DIVYA** — approves accounts + publishing
(free-stack §1, §10 Monday steps).

### 3.3 Stage C — real clinic pilot **[RECOMMENDATION: gated, undesigned on purpose]**

Authenticated product a clinic actually uses, with real PHI, on paid
HIPAA-eligible infrastructure under signed BAAs. **No PHI schema is
designed in this document** (§5.4) — designing one now, before vendor/BAA/
legal facts exist, would create a false sense of readiness. Gate checklist:
free-stack §3; summary in §13.3 here. **DECISION PENDING DIVYA** + clinic
agreement + budget, in that order.

```mermaid
flowchart TB
    subgraph A["Stage A — local (FACT, today)"]
        A1["Python stdlib core<br/>src/pacopilot"] --> A2["14 tests · golden evals<br/>scripts/demo.py"]
        A3["docs/overview.html<br/>browser-only demo"]
    end
    subgraph B["Stage B — public synthetic demo (RECOMMENDATION)"]
        B1["Cloudflare Pages<br/>static landing + demo"]
        B2["Pages Functions (TS)<br/>thin /api/v1 — §6"]
        B3["Cloudflare D1<br/>synthetic cases · audit chain<br/>waitlist — §5"]
        B4["Mock/rules engine<br/>default + fallback"]
        B5["Groq (optional)<br/>synthetic only, server key"]
        B1 --> B2 --> B3
        B2 --> B4
        B2 -. optional .-> B5
        B5 -. rate-limited / error .-> B4
    end
    subgraph C["Stage C — real clinic pilot (GATED)"]
        C1["HIPAA/BAA gate<br/>free-stack §3"]
        C2["Paid HIPAA-eligible stack<br/>SSO/MFA · RBAC · retention<br/>designed only after gate"]
        C1 --> C2
    end
    A -- "Divya approves<br/>accounts + publishing" --> B
    B -- "BAA + security review<br/>+ clinic agreement + budget" --> C
```

---

## 4. Stage B component + data-flow design

### 4.1 Components **[RECOMMENDATION]**

| Component | Responsibility | Must never |
|---|---|---|
| Pages static site | Landing + interactive demo (`overview.html` lineage); works fully with the API down; "Synthetic demo — no PHI" in hero, panels, footer | Load external assets that could track or break offline use; embed any API key |
| Browser demo logic | Preset synthetic cases first; free-text labelled synthetic-only; client PII-pattern block mirroring `validation.py`; approval/audit **mock**, labelled as mock | Send visitor-typed text anywhere unless an approved feature needs it (§6.5) |
| Pages Functions API (`/api/v1`) | Synthetic-only guard, validation flags, triage/prior-auth via mock (or Groq), approval gate, export, waitlist; rate limiting; idempotency; hash-chained audit writes | Accept/store/log PHI-pattern input; auto-submit; return another visitor's case |
| Rules engine (TS port) | Parity port of triage/extraction/checklist/approval rules; golden-vector parity tests against the Python core (§9) | Drift from Python semantics silently — parity tests are the contract |
| Groq adapter (optional) | Live-AI extraction/triage for synthetic text behind the same interface + citation checks; timeout + fallback to mock | Receive PII-flagged text; hold its key in browser code; bypass citations/flags |
| D1 database | Synthetic cases + results, approvals, audit hash chain, waitlist, idempotency keys (§5) | Store PHI, case free-text beyond labelled synthetic cases, or audit payloads |
| Sentry (scrubbed) | Error type + stack from Functions, after §10 scrubbing | Receive message/case text, request bodies, or user-typed strings |
| PostHog (counts only) | Named events + counts (`demo_triage_run`, …), autocapture + replay off | Receive free-text properties, case content, or identifiers |
| Resend (waitlist only) | Waitlist confirmation/notification email with fixed templates | Include case content or visitor-typed text in any template variable |

### 4.2 Data flow with trust boundaries

```mermaid
flowchart LR
    subgraph Browser["Visitor browser (untrusted input)"]
        UI["Demo UI<br/>presets + labelled<br/>synthetic free-text"]
        CVAL["Client PII-pattern<br/>block (mirror)"]
        UI --> CVAL
    end
    subgraph Edge["Cloudflare edge (Stage B, synthetic only)"]
        API["Pages Functions /api/v1<br/>synthetic-only guard §6.5<br/>rate limit · idempotency"]
        RULES["Rules engine (mock)<br/>triage · extract · checklist<br/>approval gate"]
        AUDW["Audit writer<br/>hash-only, hash-chained"]
        API --> RULES
        API --> AUDW
    end
    subgraph Store["D1 (synthetic only)"]
        DB[("synthetic_cases · triage_results<br/>extractions · checklists<br/>approvals · audit_events<br/>waitlist · idempotency_keys")]
    end
    subgraph Third["Third parties (scrubbed, optional)"]
        GROQ["Groq<br/>synthetic prompts only"]
        SENT["Sentry<br/>error type + stack"]
        PH["PostHog<br/>event counts only"]
        RES["Resend<br/>waitlist email only"]
    end
    CVAL -- "HTTPS, synthetic_ack<br/>Idempotency-Key" --> API
    API --> DB
    AUDW --> DB
    API -. "optional, synthetic only<br/>key server-side" .-> GROQ
    GROQ -. "timeout / 429 → mock" .-> RULES
    API -. "scrubbed" .-> SENT
    UI -. "counts only" .-> PH
    API -. "fixed template" .-> RES
    API -- "422 SYNTHETIC_ONLY_VIOLATION<br/>text not stored, not logged" --> UI
```

Data rules **[FACT, free-stack §5]** carried into this design unchanged:
synthetic demo cases may live in browser/D1; visitor-typed text stays in
the browser unless an approved feature explicitly needs it, with PII
patterns blocked; waitlist emails only with consent + plain-English
notice; analytics counts only; scrubbed errors only; **real PHI nowhere
in Stage B**; employer data/IP nowhere; secrets server-side env/vault
only, never browser code or git.

### 4.3 Sequence — prior-auth packet with approval gate (Stage B)

```mermaid
sequenceDiagram
    actor V as Visitor (demo reviewer)
    participant UI as Browser demo
    participant API as Pages Functions /api/v1
    participant R as Rules engine / Groq adapter
    participant DB as D1
    V->>UI: Pick synthetic preset (or labelled synthetic text)
    UI->>UI: Client PII-pattern check
    UI->>API: POST /prior-auth/cases (synthetic_ack, Idempotency-Key)
    API->>API: Synthetic-only guard + flags() (§6.5)
    alt PII pattern / injection / missing label
        API-->>UI: 422 SYNTHETIC_ONLY_VIOLATION (text not stored/logged)
    else clean synthetic
        API->>R: extract (citations) + checklist + draft
        R-->>API: fields+citations, missing items, draft
        API->>DB: insert case, extractions, checklist, audit event (hash chain)
        API-->>UI: 201 case (status draft, complete?, score)
        V->>UI: Review, edit draft, attach checklist docs (demo toggles)
        UI->>API: POST /prior-auth/cases/{id}/approve (reviewer, decision)
        API->>API: Gate: reviewer + timestamp + no flags + complete
        alt gate fails
            API-->>UI: 409 APPROVAL_BLOCKED (reasons, no echo of text)
        else gate passes
            API->>DB: insert approval + audit event
            UI->>API: POST /prior-auth/cases/{id}/export
            API->>DB: audit event (export)
            API-->>UI: 200 synthetic packet (labelled SYNTHETIC)
        end
    end
    Note over API,DB: No auto-submit path exists.<br/>Export is a download for the human reviewer.
```

### 4.4 Sequence — inbox triage (Stage B)

```mermaid
sequenceDiagram
    actor V as Visitor
    participant UI as Browser demo
    participant API as Pages Functions /api/v1
    participant R as Rules engine
    participant DB as D1
    V->>UI: Synthetic inbox message (preset first)
    UI->>API: POST /triage (synthetic_ack, Idempotency-Key)
    API->>API: Synthetic-only guard + flags()
    alt flagged
        API-->>UI: 422 SYNTHETIC_ONLY_VIOLATION
    else clean
        API->>R: triage()
        R-->>API: category, priority, route_to, draft_reply
        API->>DB: insert case + triage result + audit event
        API-->>UI: 201 (urgent → nurse_queue, P0)
        Note over UI: Draft is for human approve/edit.<br/>Nothing is sent by the system.
    end
```

---

## 5. Data model

### 5.1 Current model (Stage A) **[FACT]**

In-memory dicts, mirrored loosely by `schemas/*.schema.json`:

| Record | Fields today |
|---|---|
| Case input | `text`, `attached[]` (doc-type strings) |
| Triage result | `category`, `priority`, `route_to`, `draft_reply`, `status: draft` |
| Extraction | per field (`payer`, `service`, `cpt`, `icd10`, `denial_reason`, `deadline`, `member_id`): `{value, citation}`; missing = `{null, null}` |
| Checklist | `missing_fields[]`, `missing_docs[]`, `complete`, `score` |
| Pipeline result | `flags[]`, `extraction`, `checklist`, `draft`, `status: draft\|approved` |
| Approval | `reviewer`, `approved_at` (attached only after the gate passes) |
| Audit entry | `event`, `ts`, `sha256` (hash of payload; payload never stored) |
| Export packet | `packet` (draft text), `checklist`, `approval` |

### 5.2 Proposed Stage B D1 schema **[RECOMMENDATION]**

SQLite-shaped SQL for Cloudflare D1. Design rules:

- **Synthetic-only is a schema property**, not a comment: every case row
  carries `synthetic_label = 1` (CHECK-enforced) and a `source_kind`; there
  are deliberately **no columns for patient name, DOB, MRN, or real member
  ID** — `member_id` accepts only the `SYN-…` shape the extractor already
  enforces **[FACT]**.
- **Audit stores hashes, never payloads** (extends `audit.py` **[FACT]**),
  chained with `prev_hash` (closes limitation L3 at Stage B).
- Visitor free-text is stored **only** for approved saved-synthetic-case
  features, only after the §6.5 guard passes, with a retention TTL (§5.3).
  The default demo stores nothing (browser-only) — D1 is added for a named
  need (D3).
- IDs are opaque UUIDs; timestamps are UTC ISO-8601 text; JSON columns are
  validated by the API before insert (D1/SQLite has no JSON schema).

```sql
-- Clinic Ops Copilot — Stage B (synthetic demo) D1 schema. PROPOSED, not applied.
-- No PHI columns exist by design. Applying this requires Divya's approval (D3).

CREATE TABLE synthetic_cases (
  id              TEXT PRIMARY KEY,               -- UUID, opaque
  kind            TEXT NOT NULL CHECK (kind IN ('triage','prior_auth')),
  source_kind     TEXT NOT NULL CHECK (source_kind IN ('preset','visitor_synthetic')),
  synthetic_label INTEGER NOT NULL DEFAULT 1 CHECK (synthetic_label = 1),
  input_text      TEXT,                           -- labelled synthetic text only; NULL for preset-only flows that need no storage
  input_sha256    TEXT NOT NULL,                  -- hash of canonical input, for audit correlation
  status          TEXT NOT NULL DEFAULT 'draft'
                  CHECK (status IN ('draft','approved','rejected','exported','expired')),
  flags_json      TEXT NOT NULL DEFAULT '[]',     -- validation flags at intake; non-empty blocks approval
  created_at      TEXT NOT NULL,                  -- UTC ISO-8601
  expires_at      TEXT NOT NULL                   -- retention TTL (§5.3); purge job deletes past this
);
CREATE INDEX idx_cases_status_created ON synthetic_cases (status, created_at);
CREATE INDEX idx_cases_expires ON synthetic_cases (expires_at);

CREATE TABLE triage_results (
  id          TEXT PRIMARY KEY,
  case_id     TEXT NOT NULL REFERENCES synthetic_cases(id) ON DELETE CASCADE,
  category    TEXT NOT NULL CHECK (category IN
              ('urgent_clinical','billing_priorauth','scheduling','general')),
  priority    TEXT NOT NULL CHECK (priority IN ('P0','P2','P3')),
  route_to    TEXT NOT NULL CHECK (route_to IN ('nurse_queue','front_desk')),
  draft_reply TEXT NOT NULL,                      -- template draft; must not echo visitor input (L1 fix)
  engine      TEXT NOT NULL CHECK (engine IN ('mock','groq')),
  prompt_version TEXT,                            -- e.g. 'triage-v1'; NULL for pure rules
  created_at  TEXT NOT NULL
);
CREATE INDEX idx_triage_case ON triage_results (case_id);

CREATE TABLE extractions (
  id            TEXT PRIMARY KEY,
  case_id       TEXT NOT NULL REFERENCES synthetic_cases(id) ON DELETE CASCADE,
  field_name    TEXT NOT NULL CHECK (field_name IN
                ('payer','service','cpt','icd10','denial_reason','deadline','member_id')),
  value_text    TEXT,                             -- NULL = missing, flagged, never invented
  citation_line INTEGER,                          -- 1-based source line; NULL iff value_text IS NULL
  citation_text TEXT,                             -- synthetic source line only
  engine        TEXT NOT NULL CHECK (engine IN ('mock','groq')),
  prompt_version TEXT,                            -- e.g. 'extract-v1'
  created_at    TEXT NOT NULL,
  CHECK ((value_text IS NULL) = (citation_line IS NULL)),
  CHECK (field_name <> 'member_id' OR value_text IS NULL OR value_text LIKE 'SYN-%')
);
CREATE INDEX idx_extractions_case ON extractions (case_id);

CREATE TABLE checklists (
  id             TEXT PRIMARY KEY,
  case_id        TEXT NOT NULL REFERENCES synthetic_cases(id) ON DELETE CASCADE,
  complete       INTEGER NOT NULL CHECK (complete IN (0,1)),
  score          INTEGER NOT NULL CHECK (score BETWEEN 0 AND 100),
  missing_fields_json TEXT NOT NULL DEFAULT '[]',
  missing_docs_json   TEXT NOT NULL DEFAULT '[]',
  attached_docs_json  TEXT NOT NULL DEFAULT '[]', -- doc-type strings only, never document contents
  created_at     TEXT NOT NULL
);
CREATE INDEX idx_checklists_case ON checklists (case_id);

CREATE TABLE approvals (
  id            TEXT PRIMARY KEY,
  case_id       TEXT NOT NULL REFERENCES synthetic_cases(id) ON DELETE CASCADE,
  reviewer      TEXT NOT NULL,                    -- demo reviewer display name; Stage C identity is a gated design (§5.4)
  decision      TEXT NOT NULL CHECK (decision IN ('approved','rejected','changes_requested')),
  checklist_complete INTEGER NOT NULL CHECK (checklist_complete IN (0,1)),
  flags_clear   INTEGER NOT NULL CHECK (flags_clear IN (0,1)),
  decided_at    TEXT NOT NULL,
  -- The gate, in the schema: approval requires complete checklist + clear flags.
  CHECK (decision <> 'approved' OR (checklist_complete = 1 AND flags_clear = 1))
);
CREATE INDEX idx_approvals_case ON approvals (case_id);

CREATE TABLE audit_events (
  seq          INTEGER PRIMARY KEY AUTOINCREMENT, -- chain order
  id           TEXT NOT NULL UNIQUE,              -- UUID
  case_id      TEXT REFERENCES synthetic_cases(id) ON DELETE SET NULL,
  event_type   TEXT NOT NULL CHECK (event_type IN
               ('case_created','triage_run','extraction_run','checklist_run',
                'approval_decided','exported','guard_rejected','waitlist_joined',
                'case_expired','admin_action')),
  actor_type   TEXT NOT NULL CHECK (actor_type IN ('visitor','reviewer','system')),
  payload_sha256 TEXT NOT NULL,                   -- hash only; payload NEVER stored
  prev_hash    TEXT NOT NULL,                     -- entry_hash of seq-1; genesis = 64 zeros
  entry_hash   TEXT NOT NULL UNIQUE,              -- SHA-256(prev_hash || seq || event_type || payload_sha256 || created_at)
  created_at   TEXT NOT NULL
);
CREATE INDEX idx_audit_case ON audit_events (case_id, seq);

CREATE TABLE waitlist (
  id           TEXT PRIMARY KEY,
  email        TEXT NOT NULL UNIQUE,              -- PII (not PHI): consent + notice required; never case content
  consent_at   TEXT NOT NULL,
  source       TEXT NOT NULL DEFAULT 'landing',
  status       TEXT NOT NULL DEFAULT 'waiting'
               CHECK (status IN ('waiting','invited','unsubscribed','deleted')),
  created_at   TEXT NOT NULL
);

CREATE TABLE idempotency_keys (
  key          TEXT PRIMARY KEY,                  -- client-supplied Idempotency-Key
  route        TEXT NOT NULL,
  request_sha256 TEXT NOT NULL,                   -- same key + different body = 409 (§6.4)
  response_status INTEGER NOT NULL,
  response_body_json TEXT NOT NULL,               -- synthetic response only; no visitor text beyond case ids/status
  created_at   TEXT NOT NULL,
  expires_at   TEXT NOT NULL                      -- 24h (§6.4)
);
```

**[RECOMMENDATION] Migration discipline:** numbered SQL migrations in
`db/migrations/NNNN_name.sql`, applied only with Divya's approval, each
with a written rollback (or "forward-fix only" note for additive changes).
No migration ever adds a PHI-shaped column in Stage B; a schema review
checklist item (§11 S-18) enforces this.

### 5.3 Retention and deletion (Stage B) **[RECOMMENDATION]**

| Data | Retention pick | Mechanism |
|---|---|---|
| Saved synthetic cases + results | 30 days, then purge | `expires_at` + scheduled purge; audit event `case_expired` (hash-only) |
| Audit events | Keep for the life of the demo (hashes only, no payloads) | Export before any DB deletion; chain verification script (§10) |
| Waitlist emails | Until unsubscribe/deletion request | `status` transitions; hard-delete on request; Resend suppression honoured |
| Idempotency keys | 24 hours | `expires_at` purge |
| Rejected (guard) input | **Zero retention** — never stored, never logged | §6.5; only a `guard_rejected` audit hash + count |

### 5.4 Stage C data design — deliberately not designed **[RECOMMENDATION]**

**No PHI schema until the BAA gate.** What exists now is only the gate and
the questions the design must answer *after* it, with vendor/legal facts in
hand (free-stack §3):

1. BAAs signed with every vendor storing/processing/transmitting PHI
   (hosting, database, AI, email, monitoring) — paid HIPAA-eligible plans.
2. Security review (doc 07): encryption in transit/at rest, least-privilege
   access, SSO/MFA, RBAC (front desk / nurse / reviewer / admin),
   append-only audit with defined retention, backups + restore tests,
   incident response, vulnerability management.
3. Clinic agreement: covered-entity/business-associate roles, data
   ownership, retention/deletion, breach notification.
4. Clinical safety: urgent-escalation recall measured on a real eval set,
   human gate enforced in code, shadow-mode rollout (doc 06).
5. Legal/insurance: employer side-project policy, entity, liability cover.
6. Budget approved by Divya from real quotes.

Only then are tenancy, identity, PHI entities, EHR/fax/payer integration
shapes, and data-residency designed — as a new ADR set, not an extension
of the Stage B schema. The Stage B synthetic schema must never be
"upgraded" in place to hold PHI.

---

## 6. API contracts (proposed, Stage B)

**[RECOMMENDATION]** REST under `/api/v1`, JSON only, same-origin from the
Pages site. The contract is host-neutral: if D1/D2 change, the contract
survives. Nothing here is implemented yet; implementing it is gated on
Divya approving Stage B (D1/D2).

### 6.1 Endpoints

| Method + path | Purpose | Success | Notes |
|---|---|---|---|
| `GET /api/v1/health` | Liveness + version + engine mode (`mock`/`groq`/`mock-fallback`) | `200` | No auth; no data; safe for uptime checks |
| `POST /api/v1/triage` | Classify one synthetic inbox message → category/priority/route/draft | `201` | Synthetic-only guard; creates a synthetic case |
| `POST /api/v1/prior-auth/cases` | Synthetic denial/prior-auth text + attached doc-types → cited extraction + checklist + draft | `201` | Synthetic-only guard; status `draft` |
| `GET /api/v1/prior-auth/cases/{id}` | Fetch one synthetic case (extraction, checklist, approval state) | `200` | Opaque UUID; `404` for unknown/expired — never list other visitors' cases |
| `POST /api/v1/prior-auth/cases/{id}/approve` | Human gate: `{reviewer, decision}` | `200` | `409 APPROVAL_BLOCKED` unless reviewer + complete + flags clear |
| `POST /api/v1/prior-auth/cases/{id}/export` | Export approved synthetic packet | `200` | `409` unless approved; packet labelled SYNTHETIC; **no auto-submit endpoint exists** |
| `POST /api/v1/waitlist` | Join waitlist `{email, consent: true}` | `201` | Only if waitlist approved (D8); fixed-template email via Resend |

Deliberately absent: any submit/send-to-payer/clinic endpoint, any
list/search over cases, any endpoint accepting document uploads or real
identifiers. Adding one is a new decision, not an iteration.

### 6.2 Example payloads (synthetic only)

```json
// POST /api/v1/triage  →
{ "synthetic_ack": true,
  "text": "SYNTHETIC MESSAGE\nI need to reschedule my appointment and ask about a prior auth denial." }

// 201 ←
{ "case_id": "…uuid…", "category": "billing_priorauth", "priority": "P2",
  "route_to": "front_desk", "draft_reply": "[DRAFT reply - human review] …",
  "flags": [], "engine": "mock", "status": "draft" }
```

```json
// POST /api/v1/prior-auth/cases  →
{ "synthetic_ack": true,
  "text": "SYNTHETIC CASE\nPayer: Example Health Plan\nService: MRI lumbar spine\nCPT: 72148\n…\nMember ID: SYN-1001\n",
  "attached": ["clinical_notes","order","eligibility_check","payer_policy_excerpt"] }

// 201 ← (abridged)
{ "case_id": "…uuid…", "status": "draft", "flags": [],
  "extraction": { "cpt": {"value": "72148", "citation": "line 4: CPT: 72148"}, "…": {} },
  "checklist": {"complete": true, "score": 100, "missing_fields": [], "missing_docs": []},
  "draft": "Dear Example Health Plan, … [DRAFT - human review required]",
  "engine": "mock" }
```

```json
// POST /api/v1/prior-auth/cases/{id}/approve  →
{ "reviewer": "Demo Reviewer", "decision": "approved" }
// 200 ← { "case_id": "…", "status": "approved", "approval": {"reviewer": "Demo Reviewer", "approved_at": "…UTC…"} }
```

### 6.3 Errors

Uniform envelope; **error responses never echo visitor text**:

```json
{ "error": { "code": "SYNTHETIC_ONLY_VIOLATION",
             "message": "This demo accepts synthetic text only. Remove anything that looks like real patient information and label the text SYNTHETIC.",
             "request_id": "…uuid…", "details": {"flags": ["pii:phone"]} } }
```

| HTTP | Code | When |
|---|---|---|
| 400 | `VALIDATION_ERROR` | Malformed JSON, missing `synthetic_ack`, unknown `attached` doc-type, oversize body |
| 401 / 403 | `UNAUTHORIZED` / `FORBIDDEN` | Admin/Access-protected routes only (public demo routes need no login, D10) |
| 404 | `NOT_FOUND` | Unknown or expired case id |
| 409 | `APPROVAL_BLOCKED` | Approve/export attempted while flags present, checklist incomplete, or not yet approved |
| 409 | `IDEMPOTENCY_CONFLICT` | Same `Idempotency-Key`, different request body |
| 413 | `PAYLOAD_TOO_LARGE` | Body over the §6.5 size caps |
| 422 | `SYNTHETIC_ONLY_VIOLATION` | PII pattern, prompt injection, missing synthetic label, non-`SYN-` member ID |
| 429 | `RATE_LIMITED` | Per-IP cap hit (§6.4); `Retry-After` header set |
| 503 | `ENGINE_UNAVAILABLE` | Only if mock fallback itself fails — Groq failure alone degrades to mock, never 503 |

### 6.4 Auth, rate limits, idempotency **[RECOMMENDATION]**

- **Auth:** public synthetic-demo routes are anonymous (D10) and therefore
  carry the strictest guard + rate limits. Any admin/saved-cases surface
  sits behind Cloudflare Access with demo accounts only. Stage C identity
  (SSO/MFA/RBAC) is designed only after the BAA gate (§5.4). API keys, if
  ever issued for the demo, are server-side secrets — never in browser
  code — and are revocable in the kill switch (§13.2).
- **Rate limits (proposed starting caps, tune from PostHog counts):**
  triage 30/min/IP, prior-auth create 10/min/IP, approve/export 30/min/IP,
  waitlist 5/hour/IP, health exempt. Purpose: a bot must not burn the
  100k requests/day Workers free allowance or the Groq quota (free-stack
  §8.4). Limits are enforced in the Function; the counter store (D1 vs
  edge) is an implementation detail verified at build time — the caps and
  the 429 contract are the decision.
- **Idempotency:** `Idempotency-Key` (UUID) **required** on every POST.
  Same key + same body hash within 24h replays the stored response; same
  key + different body → `409 IDEMPOTENCY_CONFLICT`. This makes double-
  clicks and retries safe, including approve/export.
- **CORS / headers:** same-origin only (no wildcard CORS); security
  headers (`Content-Security-Policy` without external origins,
  `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer`,
  frame protection) set on site + API (§11 S-19 verifies).

### 6.5 Synthetic-only guard (server-side, every mutating route)

In order, before any storage, engine call, or third-party call:

1. `Content-Type: application/json`; body size caps (triage text ≤ 8,000
   chars, prior-auth text ≤ 20,000 chars — **[RECOMMENDATION]** starting
   caps, generous vs. the synthetic examples **[FACT]**).
2. `synthetic_ack: true` required; text must contain the `SYNTHETIC`
   label (mirrors `validation.py` **[FACT]**).
3. PII-pattern + prompt-injection scan (expanded set, §11 S-17). Any hit →
   `422`, text **not stored, not logged, not sent to Groq/Sentry/PostHog**;
   only a hash-only `guard_rejected` audit event + count.
4. `member_id`, if present, must match `SYN-[0-9]+` (extractor already
   enforces **[FACT]**; schema CHECK repeats it, §5.2).
5. Only then: rules/Groq, persistence (if approved feature), audit write.

The browser-side block is UX; this guard is the control. A request that
bypasses the browser gets the same refusal.
---

## 7. ADR table — tool/service decisions

Free limits/costs below are quoted **only** from
[free-stack-and-deployment-plan.md](free-stack-and-deployment-plan.md)
(verified December 2026, official URLs there). Re-verify on signup day.
"Cost" for every Stage B pick is $0 within those limits, hard-capped.

| ADR | **[RECOMMENDATION] pick** | Alternatives considered | Free limit / cost **[FACT, free-stack]** | Rationale | Reversibility |
|---|---|---|---|---|---|
| ADR-01 Static host | **Cloudflare Pages** | GitHub Pages, Vercel Hobby, Netlify Free, HF Spaces | Pages: 500 builds/mo, 20,000 files/site, 25 MiB/file, unlimited static requests/bandwidth; Functions billed as Workers 100k req/day free | Commercially usable + generous + hard-capped; terms are the binding constraint | High — single HTML file; Netlify is the named backup |
| ADR-02 API compute | **Pages Functions** (Workers runtime) | Separate Worker, FastAPI service, Supabase Edge Functions | Workers Free: 100,000 requests/day, 10 ms CPU/request — thin API only, no heavy compute in-Worker | Co-located with site, same allowance, one vendor core | High — §6 REST contract is portable |
| ADR-03 Database | **None first → Cloudflare D1** for approved shared state | Supabase Free (Postgres + auth + storage) | D1 Free: 10 databases, 500 MB/database, 5 GB total. Supabase Free: 500 MB DB, 1 GB storage, 5 GB egress, 50k MAU; **pauses after inactivity; no HIPAA claim on free** | Static-first demo can't break on a paused DB; D1 pairs with Functions; Supabase pause breaks a demo link after a quiet week and must never look PHI-ready | High — SQLite-shaped schema (§5.2), dump/export |
| ADR-04 AI | **Mock/rules default + fallback; Groq optional** behind adapter | Groq-only, other hosted LLMs, self-hosted | Mock: $0, offline, no key, no data leaves device **[FACT]**. Groq free: rate-limited per model (requests/tokens per minute and day) | Demo always works AI-off; Groq can refuse mid-demo, so it sits behind the mock, synthetic prompts only, key server-side | High — one adapter interface; delete key to disable |
| ADR-05 Language | **TypeScript (Stage B edge/UI) + Python stdlib core retained** | Python/FastAPI backend, all-TypeScript rewrite, all-Python static only | $0 either way (stdlib / Workers free allowance above) | Functions are TS-native; FastAPI needs a second host for zero demo gain; Python core + evals stay the tested reference; parity tests bind the port (§9). FastAPI/React revisited only at Stage C design | Medium — rules are small + golden-tested |
| ADR-06 Auth (Stage B) | **Anonymous public demo; Cloudflare Access** if admin view approved | Supabase Auth, custom auth | **[Estimate, free-stack §2.5]** free tiers cover demo-scale users; verify at signup | No clinic accounts/PHI in Stage B; custom auth is liability without benefit | High |
| ADR-07 Analytics | **PostHog counts-only, after first share + notice** | None, other analytics | PostHog Free: 1M events/month | Event names + counts only; no PHI, no free-text properties, no session replay of case text; respect Do Not Track | High — remove snippet/project |
| ADR-08 Error monitoring | **Sentry scrubbed, when Functions exist** | None, host logs only | Sentry Free: 5k errors/month | Error type + stack only; never message/case/user-typed text (§10) | High — remove SDK |
| ADR-09 Email | **Resend waitlist-only, if waitlist approved** | None, other transactional email | Resend Free: 3,000 emails/month; needs owned domain + SPF/DKIM | Fixed templates, no case content ever; domain purchase is a deliberate Divya decision | High — list in D1 |
| ADR-10 Rejected: Vercel | **Rejected for Stage B** | Vercel paid/commercial plan later | Hobby is for **non-commercial use** **[FACT]** | Product demo with commercial intent doesn't fit Hobby terms | Revisit only on a commercial-appropriate paid plan with Divya's approval |
| ADR-11 Rejected: GitHub Pages | **Rejected as product home** (portfolio mirror only) | — | Free for public repos; not intended for commercial SaaS/online-business use **[FACT]** | Wrong terms + forces repo public; repo is private **[FACT]** | n/a |
| ADR-12 Backup: Netlify | **Backup host only** if Cloudflare signup hits a snag | — | Credit-based: 300 credits/month Free, hard stop when credits run out **[FACT]** | Workable, but builds+bandwidth+functions share one small pool; easier to hit the wall mid-demo | Backup keeps ADR-01 reversible |
| ADR-13 Audit | **Hash-only + hash-chained** (§5.2) | Full-payload audit, third-party audit service | $0 (D1 rows of hashes) | Tamper-evident without storing anything sensitive; extends `audit.py` **[FACT]** | High — exportable chain |
| ADR-14 PHI stack | **Nothing chosen; BAA gate first** (§5.4) | Any free tier (rejected), HIPAA-focused hosts (Stage C) | No assessed free tier carries a BAA **[FACT, free-stack §3]** | Choosing now would be guessing with legal consequences | Gate, not a pick |

---

## 8. Architecture principles **[RECOMMENDATION]**

1. **Static-first, backend only for named shared state.** The demo must
   work with the API, database, and AI all down (free-stack §4).
2. **Safety logic is domain logic.** Validation flags, citations, checklist,
   and the approval gate live in the core rules and are re-enforced at the
   API and schema layers — never only in the UI.
3. **Synthetic-only by construction.** Labels, guards, schema CHECKs, and
   absent PHI columns; a rule that depends on everyone remembering it is
   not a control.
4. **Hash-only audit, counts-only telemetry.** If a signal would be
   sensitive in Stage C, it is not collected in Stage B either (§10).
5. **One vendor core, removable satellites.** Cloudflare for site/API/DB;
   Groq/PostHog/Sentry/Resend each deletable without touching the core.
6. **Portable contracts.** REST (§6) + SQLite-shaped schema (§5.2) +
   single-file demo keep every Stage B pick reversible (ADR table, §7).
7. **Gates over momentum.** Signup, spend, publish, and clinic steps wait
   for Divya / the BAA gate even when a free tier makes them one click away.

## 9. Development standards **[RECOMMENDATION]**

- **One phase at a time, small reviewable change** (SKILLS.md agent loop
  **[FACT]**): read docs 01–04 before coding a feature; reuse existing
  helpers; **no new dependency without asking** (license, maintenance,
  supply-chain check per SECURITY.md **[FACT]**).
- **Python core stays stdlib-only** until Divya approves otherwise; tests
  via `python3 -m unittest discover -s tests` (14 today **[FACT]**).
- **TypeScript (Stage B):** strict mode; no framework for the landing/demo
  (standalone HTML lineage); Functions code in `functions/api/v1/…` with
  shared rules in one module; zero runtime dependencies at first — every
  added dependency needs the SECURITY.md review + a §11 checklist update.
- **Parity contract:** the TS rules port must pass golden-vector tests
  generated from the Python core (same inputs → same category/priority/
  route, extraction values+citations, checklist, flags, gate behaviour).
  Python is the reference; TS drift fails CI, not production.
- **Schemas are contracts:** tighten `schemas/*.schema.json` (L2) before
  freezing §6; validate API request/response fixtures against them in
  tests; version breaking changes (`/api/v2`), never silently mutate v1.
- **Prompts are versioned** (`prompts/*-v1.md` **[FACT]**); any prompt or
  model change runs evals before/after and ships only with no regression
  (doc 08); prompt version is recorded on every AI-produced row (§5.2).
- **Citation rule in code:** an extraction field without a citation is
  `null` + flagged. LLM output failing citation/shape checks is discarded
  to the mock result, never repaired by inventing values.
- **Definition of done:** tests + demo + evals run with proof attached;
  docs 05/10 + CHANGELOG updated in the same change; security checklist
  (§11) re-checked — new surface = new checklist row with owner/trigger/
  verification, or the change doesn't merge.
- **Accessibility/performance budget (demo):** keyboard-operable demo,
  labelled synthetic warnings readable without colour alone, single-file
  page kept tens-of-KB scale with no external assets **[FACT: current
  `overview.html` shape]**; any regression is a deliberate decision.
- **Git:** private repo **[FACT]**; local history is the full record,
  snapshot pushes only as Divya directs; no auto-merge/deploy/publish
  without Divya's approval (SKILLS.md hard rules **[FACT]**).

## 10. Logging & observability — no-PHI by construction

**[RECOMMENDATION]** Log ids, counts, hashes, and enums. Never log
payloads, prompts, case text, visitor text, emails, or identifiers
(SECURITY.md **[FACT]** — this section operationalises it).

| Signal | Allowed | Forbidden |
|---|---|---|
| Function logs | `request_id`, route, status, error **code**, latency bucket, engine (`mock`/`groq`/`fallback`), flag **names** (e.g. `pii:phone`) | Request/response bodies, text, draft content, reviewer free-text, IP beyond rate-limit counters |
| Audit events (D1) | Event type, actor type, case UUID, payload **hash**, chain hashes, timestamp | Payload itself, in any encoding |
| Sentry | Error type, stack, route, release version — scrubbed in `beforeSend` with a deny-list | Message text, case text, user-typed strings, breadcrumbs containing input |
| PostHog | Event names + counts (`demo_triage_run`, `demo_packet_approved`, `waitlist_joined`), coarse page path | Free-text properties, case ids tied to text, session replay, autocapture |
| Resend | Fixed templates; waitlist email address as recipient only | Case content or visitor text in subject/body/variables |
| Groq calls | Synthetic prompt only, after guard; log model + token counts + latency | PII-flagged text (guard blocks first), key material, prompt text in logs |

**Health & alerts [RECOMMENDATION]:** `GET /api/v1/health` for uptime;
monthly 5-minute usage-vs-free-limits ritual logged in doc 10 (free-stack
§8.3 **[FACT]**); alert thresholds are "investigate, don't auto-upgrade":
>10% of any free limit at demo scale, any `guard_rejected` spike (possible
PHI-pasting or abuse), audit-chain verification failure (stop + tell
Divya), Groq fallback rate spike. **Audit verification:** a script
recomputes the §5.2 chain (`entry_hash` from `prev_hash` + fields) and
fails loudly on any gap — run in CI against fixtures and on demand against
D1 exports.

---

## 11. Security — zero loose ends

Divya's instruction: **absolutely no loose ends in security.** Every item
below is therefore in exactly one of two states — **Closed now** (with
evidence) or **Gated** (exact trigger + owner + verification method). There
is no "TBD", "later", or ownerless item. If a future change creates a new
security surface, it adds a row here in the same change (§9 definition of
done) or it does not merge.

Owners: **Divya** (decisions, accounts, spend, clinic/legal), **tim**
(build, verify, report), **system** (enforced in code/schema/CI once built).

### 11.1 Closed now (verified 2026-12-24)

| ID | Item | Status | Owner | Trigger | Verification / evidence |
|---|---|---|---|---|---|
| S-01 | No secrets in repo | **Closed now** | tim | Every commit | Secret-pattern scan 2026-12-24: no high-confidence secret patterns (API-key/private-key/token shapes) in tracked files; keyword hits are policy prose only. Re-run scan before every commit/push |
| S-02 | `.gitignore` covers secrets/env | **Closed now** | tim | — | `.gitignore` present; `git check-ignore` verified 2026-12-24 for `.env`, `*.pem`, `credentials*`, `*secret*`, `.wrangler/` (plus `*.key`, `.env.*` except `.env.example`, venv/node/dist) |
| S-03 | `.env.example` names only | **Closed now** | tim | — | Verified 2026-12-24: `LLM_PROVIDER` / `LLM_API_KEY` names with empty values; SECURITY.md: keys via env/vault only |
| S-04 | SECURITY.md policy in place | **Closed now** | tim | — | `SECURITY.md` at repo root: no secrets/PHI/employer data, human gate, hash-only logging, dependency review, free-tier synthetic-only, rotate-then-purge on leak; pointer added to this checklist |
| S-05 | Hash-only audit | **Closed now** | system | — | `src/pacopilot/audit.py`: payload SHA-256-hashed, never stored; demo prints hash entry. (Chaining is S-16, gated to Stage B) |
| S-06 | PII/injection flags block approval | **Closed now** | system | — | `approval.py` raises on any flag; tests `test_pii_flag`, `test_injection_flag`, `test_missing_label`, `test_approve_incomplete_blocked` pass (14/14, 2026-12-24) |
| S-07 | Synthetic-only guard (core) | **Closed now** | system | — | `validation.py` flags missing `SYNTHETIC` label + SSN/phone/email patterns + injection phrases; extractor accepts only `SYN-…` member IDs. (Server-side API guard is S-19; pattern expansion S-17) |
| S-08 | Human approval gate; no auto-submit | **Closed now** | system | — | `export_packet()` raises pre-approval (`test_export_blocked`); no submit/send code path exists in `src/`; drafts labelled human-review |
| S-09 | Citations; missing never invented | **Closed now** | system | — | `extraction.py` value+citation or null; draft renders `MISSING` (`test_draft_no_invent`, `test_extract_cited`) |
| S-10 | No-PHI logging/analytics/email today | **Closed now** | tim | — | **[FACT]** No analytics, monitoring, email, or AI service is connected; nothing leaves the machine/browser. Rules for when they exist: §10 + S-21…S-24 |
| S-11 | No signup / spend / publish / clinic contact | **Closed now** | Divya | Any such step | **[FACT]** Stage A only; each step is DECISION PENDING DIVYA (D1–D12) with free-stack §10 sequence |
| S-12 | Zero third-party dependencies | **Closed now** | system | Adding any dependency | Python stdlib only; `overview.html` no external assets. New dependency → SECURITY.md review + new §11 row first |
| S-13 | Private repo; synthetic fixtures only | **Closed now** | Divya | Repo visibility change | Private `sayanadivya/clinic-ops-copilot` **[FACT, README]**; examples/golden cases are labelled synthetic; no employer data/IP in repo (AGENTS.md/SKILLS.md hard rules) |

### 11.2 Gated (exact trigger + owner + verification — not loose ends)

| ID | Item | Status | Owner | Trigger (exact) | Verification method / evidence required to close |
|---|---|---|---|---|---|
| S-14 | Triage-path flags + no input echo (L1) | Gated | tim | Before any Stage B endpoint **or** public demo publish, whichever first | `triage()` returns flags; draft contains no visitor text; new unit tests (PII triage flagged, urgent still P0); full suite green |
| S-15 | Tighten JSON Schemas (L2) | Gated | tim | Before §6 API contract freeze | Typed properties, `additionalProperties: false` where closed, fixture validation tests for every endpoint payload |
| S-16 | Audit hash chain (L3, D11) | Gated | tim/system | With D1 audit table (D3 approval) | Chain write + verification script; tamper fixture test fails verification; Python `audit_entry` gains `prev_hash` |
| S-17 | Expand PII/injection patterns (L4) | Gated | tim | Before public publish | Added patterns (e.g. DOB/MRN-like, spaced SSN variants) with positive+negative tests; false-positive check on golden set; guard still labelled guardrail, not de-identification |
| S-18 | No-PHI-column schema review | Gated | tim | Every D1 migration | Migration PR checklist: no patient-identifier columns, synthetic CHECKs intact; Divya approves migration before apply |
| S-19 | API guard + headers + CORS + rate limit + idempotency (§6.4–6.5) | Gated | tim/system | Stage B API build (D2 approval) | Contract tests: 422 on PII/injection/missing label with nothing stored/logged; 429 + `Retry-After`; idempotent replay + 409 conflict; header/CORS assertions |
| S-20 | Cloudflare account hardening | Gated | Divya + tim | Account creation (D1 approval) | MFA enabled; no card on file or $1 billing alert set first (free-stack §8.1); account name (never password/key) logged in doc 10; recovery owner decided (free-stack §11) |
| S-21 | Sentry scrubbing (D7) | Gated | tim | Sentry signup (Divya approval) | `beforeSend` deny-list test: synthetic PII-string error event arrives scrubbed; no request bodies/breadcrumbs with input |
| S-22 | PostHog counts-only (D6) | Gated | tim | PostHog signup (Divya approval) | Autocapture + session replay off verified in settings; event schema allow-list in code; privacy notice live; DNT respected |
| S-23 | Resend + domain SPF/DKIM (D8) | Gated | Divya + tim | Waitlist approval + domain decision | Fixed templates reviewed (no case variables); SPF/DKIM verified; unsubscribe + deletion path tested |
| S-24 | Groq terms + key handling (D4) | Gated | Divya + tim | Groq signup (Divya approval) | Terms checked for training/retention (free-stack §2.4 rule); key only in server env; guard-before-call test; 429/timeout → mock fallback test; evals before/after (doc 08) |
| S-25 | Waitlist privacy (consent, deletion) | Gated | tim | Waitlist build (D8 approval) | Consent + plain-English notice at form; deletion request hard-deletes row + Resend suppression; test both |
| S-26 | Retention purge jobs (§5.3) | Gated | system | D1 go-live (D3 approval) | Expired synthetic case purged + `case_expired` audit hash; idempotency keys purged at 24h; test with backdated fixture |
| S-27 | Kill switch + rollback | Gated | tim | Before first publish | Written steps (unpublish Pages, revoke keys, disable Functions) in doc 10; timed drill < 5 minutes (free-stack §8.6) |
| S-28 | $0 guardrails / usage ritual | Gated | tim | Stage B go-live | Monthly usage-vs-limits log in doc 10; >10% of any limit investigated, not auto-upgraded (free-stack §8.3) |
| S-29 | Dependency / supply-chain review | Gated | tim | First non-stdlib dependency (incl. TS packages) | License + maintenance + provenance recorded; lockfile committed; §11 row per dependency class; Divya approves |
| S-30 | PHI-paste incident procedure | Gated | tim | Before public publish | Written runbook: purge D1 rows/logs if real PHI was pasted despite guard, rotate nothing (no PHI store by design), tell Divya same day; tabletop walkthrough done |
| S-31 | Secret-leak response | Gated | tim + Divya | Any secret committed (hopefully never) | SECURITY.md procedure: rotate first, then purge history, tell Divya — rehearsed on paper at Stage B setup |
| S-32 | HIPAA/BAA gate (Stage C) | Gated | Divya | Any real-clinic/PHI request | Free-stack §3 checklist all signed off: BAAs, security review, clinic agreement, clinical safety, legal/insurance, budget — **no PHI before every box** |
| S-33 | Stage C identity/RBAC/encryption/audit retention | Gated | tim + Divya | After S-32, during Stage C design | Design ADR + implementation tests: SSO/MFA, role matrix enforced server-side, encryption verified, append-only audit + retention, backup restore test, pen test |
| S-34 | Clinical safety validation | Gated | Divya + tim | Before any clinic-facing claim or pilot | Urgent-escalation recall measured on agreed eval set (doc 08); shadow-mode plan (doc 06); no medical-necessity advice anywhere |
| S-35 | Employer-policy / IP confirmation | Gated | Divya | Before charging money or clinic pilot | Divya confirms side-project policy; no employer data/code/workflows used (standing rule S-13) |

**Rule:** an item moves from Gated to Closed only with its verification
evidence recorded (test output, settings screenshot description, signed
document, doc-10 entry). "We set it up" is not evidence.

---

## 12. Threat model (Stage B) **[RECOMMENDATION]**

| Threat | Control in this design | Residual / gate |
|---|---|---|
| Visitor pastes real PHI into demo | Client block + server guard 422, zero retention, synthetic presets primary, labels everywhere (§6.5) | Guard is pattern-based (L4/S-17); incident runbook S-30 |
| Prompt injection ("ignore previous… auto-submit") | Injection flag blocks approval; no auto-submit path exists; LLM output shape/citation-checked, discarded to mock on failure | S-17 pattern expansion; evals doc 08 |
| Bot burns free quotas (100k/day, Groq) | Per-IP rate limits, idempotency, hard-capped free tiers, mock fallback (§6.4) | S-19, S-28; kill switch S-27 |
| Waitlist spam / email abuse | Consent, 5/hour/IP cap, fixed templates, unsubscribe/deletion (S-23/S-25) | Double-opt-in if abuse observed — new decision then |
| Secret leakage (Groq key etc.) | Server env only, `.gitignore` S-02, scan S-01, rotate-then-purge S-31 | Account MFA S-20 |
| Analytics/monitoring content leak | Counts-only PostHog, scrubbed Sentry, §10 allow-lists | S-21/S-22 verification before go-live |
| Case enumeration (guessing UUIDs) | Opaque UUIDs, no list endpoint, 404 uniform, expiry TTL | Rate limits S-19 |
| Audit tampering | Hash chain + verification script (§10) | S-16 |
| Vendor terms/limit change | Static-first portability, Netlify backup (ADR-12), monthly ritual S-28 | Re-verify free-stack citations at signup + ritual |
| Scope creep into PHI ("just one real case") | D12/S-32 gate; schema has no PHI columns (S-18) | Divya is the gate owner; tim stops and escalates |

---

## 13. Deployment stages, gates, rollback

### 13.1 Stage gates **[RECOMMENDATION]**

| Stage | Enter when | Exit / rollback |
|---|---|---|
| A. Local **[FACT]** | Done: repo, tests, demo, $0 | n/a |
| B1. Static publish | **DECISION PENDING DIVYA**: Cloudflare account (S-20) + publish approval; S-14/S-17/S-27/S-30 closed first | Unpublish in <5 min (S-27); static file redeploys anywhere |
| B2. API + D1 | Named need approved (waitlist/saved cases); S-15/S-16/S-18/S-19/S-26 closed | Disable Functions → static demo keeps working; export D1, then delete |
| B3. Optional services | Each separately approved: Groq (S-24), PostHog (S-22), Sentry (S-21), Resend (S-23/S-25) | Remove key/snippet/SDK per service; core demo unaffected |
| C. Clinic pilot | S-32 HIPAA/BAA gate fully cleared + budget + clinic agreement | Contract-defined offboarding/deletion; never a free-tier fallback with PHI |

Monday sequence for B1/B3 is free-stack §10 **[FACT]** — decide, accounts,
publish, guardrails, optional pieces, record, share deliberately to named
people first. Nothing in that sequence happens before Divya's go-ahead in
the session.

### 13.2 Kill switch **[RECOMMENDATION]**

Unpublish the Pages site, disable Functions routes, revoke Groq/Resend
keys, pause PostHog/Sentry projects — in that order, under 5 minutes,
steps written in doc 10 at setup and drilled once (S-27). The repo and
local demo are unaffected by any kill-switch action.

### 13.3 Stage C gate summary

Free-stack §3 is authoritative: BAAs, security review (doc 07), clinic
agreement, clinical safety review, legal/insurance, Divya-approved
budget. Until all six clear: every screen/doc/demo says "Synthetic data
only — no PHI", and the product refuses PII-pattern input rather than
storing it **[FACT, free-stack §3]**.

---

## 14. Scaling & compliance triggers

From free-stack §9 **[FACT]**, with the architectural response each
trigger forces **[RECOMMENDATION]**:

| Trigger | Response |
|---|---|
| Real clinic wants a pilot with real data | **Stop. HIPAA/BAA gate (S-32).** Paid compliant stack; budget + legal first. No schema/vendor shortcuts |
| Demo traffic nears a free limit (500 builds/mo, 100k req/day, D1 500 MB/DB — free-stack §2) | Celebrate, then Divya decides: optimise or upgrade that one service. Never auto-upgrade (S-28) |
| Waitlist/feedback volume justifies email at scale | Resend paid tier or mailing-list tool, Divya-approved; still no case content in email |
| AI demo quality/rate limits frustrate visitors | Evaluate paid AI **for synthetic demo traffic only**, evals before/after; mock remains fallback |
| Charging money begins | Commercial terms everywhere, entity + tax/insurance review (S-35); GitHub Pages/Vercel Hobby were never eligible — another reason for Cloudflare |
| Vendor changes free terms/limits | Re-check free-stack citations; static-first design moves hosts quickly (ADR-12 backup) |
| Urgent-triage or extraction quality questioned | Freeze feature work; expand golden evals (doc 08); no clinic-facing claims until S-34 |
| Any guard-rejected spike or suspected PHI paste | S-30 runbook same day; consider tightening caps/labels before re-sharing link |

**Scaling shape if Stage B succeeds [RECOMMENDATION]:** static site scales
on Pages' unlimited static requests/bandwidth (free-stack §2.1); the thin
API scales to the 100k/day Workers allowance before any paid decision;
D1's 500 MB/database is orders of magnitude beyond synthetic-case volume.
The first real scaling decision is therefore commercial/compliance
(Stage C gate), not technical — by design.

---

## 15. Failure modes

| Failure | Behaviour by design **[RECOMMENDATION]** | User-visible result |
|---|---|---|
| Groq rate-limited / down / slow | Timeout → mock fallback; `engine: mock-fallback` in health/logs; evals unaffected | Demo still completes; no error banner needed |
| D1 unavailable | Static demo + browser logic keep working; API returns 503 `ENGINE_UNAVAILABLE` only for persistence routes | Triage/checklist demo usable; save/waitlist retry later |
| Pages/Workers free limit hit | Hard stop, no surprise bill (free-stack §4); S-28 ritual should catch approach first | Site/API pause; Divya decides upgrade vs wait |
| False-positive PII block on synthetic text | 422 with flag names + guidance; presets always pass (golden-tested) | Visitor edits text or uses preset; count tracked (§10) |
| Urgent message misclassified (rules) | Urgent patterns checked first **[FACT]**; draft never auto-sends; human gate on every reply | Reviewer sees draft + category; S-34 before any real use |
| LLM invents a field/code | Citation/shape check discards to mock; missing = flagged, never invented | Field shows missing; checklist blocks approval |
| Duplicate submit / double-click | Idempotency-Key replay (§6.4) | One case, one approval, one audit trail |
| Approval attempted incomplete/flagged | 409 `APPROVAL_BLOCKED` with reasons; schema CHECK repeats gate (§5.2) | Reviewer fixes checklist/flags first |
| Audit chain break detected | Verification script fails loudly; stop, tell Divya, export evidence (§10) | No silent continuation |
| Waitlist email bounces/abused | Resend suppression + status transitions; rate cap | List stays clean; deletion honoured (S-25) |
| Secret committed by mistake | Rotate first, purge history, tell Divya (S-31) | Key dead before history rewrite completes |
| Real PHI pasted despite guard | Zero-retention guard path; if stored anywhere, S-30 purge + same-day report | Visitor warned; no PHI retained by design |

---

## 16. Decisions pending Divya (approve / change)

Tim's picks are in §0. Divya closes each by approving or changing it;
gated actions (signup/spend/publish/clinic) wait for that word.

1. **Stack:** Cloudflare Pages + Functions (TS) + D1-when-needed, Python
   core retained (D1–D3, D5) — or Supabase/Netlify alternative?
2. **Publish:** synthetic demo on Cloudflare Pages in the week of
   2026-12-28 session — named-people-only link first (recommended,
   free-stack §10.7) or public immediately? Custom domain now or
   `*.pages.dev` first?
3. **Waitlist/feedback** in Stage B, or demo-only? (Drives D3/D8, S-23/S-25.)
4. **Live-AI (Groq) toggle**, or rules-mock only until evals are stronger?
   (Recommended: mock-only at first publish; Groq as a later, separate
   approval with S-24 evidence.)
5. **Analytics/monitoring from day one**, or add when traffic exists?
   (Recommended: PostHog after first share, Sentry with Functions — D6/D7.)
6. **Account access:** who besides Divya holds recovery access (S-20)?
7. **Hours split** across QA + Clinic + Tiroo, and FDE discovery interviews
   (doc 03) timing — product pacing, recorded in doc 10.

Explicitly **not** pending, because they are hard rules, not choices:
synthetic-only, no PHI on free tiers, human approval gate, no auto-submit,
hash-only audit, no employer IP/data.

---

*Written 2026-12-24. Free-tier facts are quoted only from
[free-stack-and-deployment-plan.md](free-stack-and-deployment-plan.md);
re-verify every limit on the day of any signup and update both files.
Next review: the week-of-2026-12-28 laptop session with Divya, or earlier
if any §14 trigger fires.*


## Current flow
Inbox -> All/Urgent/Packets queue -> prior-auth/denial/patient packet -> checklist per item -> doctor approval queue -> audit log. Architecture: Cloudflare Pages/Functions, triage/packet engine, Supabase, PostHog, logs/evals/alerts/monitoring.
